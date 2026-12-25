import asyncio
import importlib.util
import sys
import unittest
from pathlib import Path
from unittest.mock import Mock, patch

from fastapi import HTTPException
import requests


SERVER_PATH = Path(__file__).parents[1] / "server.py"
SPEC = importlib.util.spec_from_file_location("assessment_validation_server", SERVER_PATH)
server = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = server
SPEC.loader.exec_module(server)


class AssessmentValidationTests(unittest.TestCase):
    @patch.object(server.requests, "post")
    @patch.object(server, "auth_headers", return_value={"Authorization": "Bearer test"})
    def test_server_error_uses_local_validation_fallback(self, _auth_headers, post):
        response = Mock(status_code=500)
        error = requests.HTTPError("500 Server Error", response=response)
        response.raise_for_status.side_effect = error
        post.return_value = response
        questions = [{"title": "Question 1"}, {"title": "Question 2"}]

        result = asyncio.run(server.assessment_validate({"questions": questions}))

        self.assertEqual(result["validationMode"], "local-fallback")
        self.assertEqual(result["result"], [{"errors": []}, {"errors": []}])
        self.assertIn("temporarily unavailable", result["warning"])

    @patch.object(server.requests, "post")
    @patch.object(server, "auth_headers", return_value={"Authorization": "Bearer test"})
    def test_auth_error_does_not_bypass_validation(self, _auth_headers, post):
        response = Mock(status_code=401)
        error = requests.HTTPError("401 Client Error", response=response)
        response.raise_for_status.side_effect = error
        post.return_value = response

        with self.assertRaises(HTTPException) as raised:
            asyncio.run(server.assessment_validate({"questions": [{"title": "Question"}]}))

        self.assertEqual(raised.exception.status_code, 502)
        self.assertIn("validation failed", raised.exception.detail)

    @patch.object(server, "bytexl_post", return_value=[{"_id": "question-1"}])
    def test_upload_uses_batch_import_endpoint_for_all_question_types(self, bytexl_post):
        questions = [
            {"title": "Question 1", "type": "multipleChoice"},
            {"title": "Question 2", "type": "coding"},
        ]

        result = asyncio.run(server.assessment_upload({"questions": questions}))

        bytexl_post.assert_called_once_with("/api/questions/batch", questions)
        self.assertEqual(result["result"], [{"_id": "question-1", "uploadAction": "created"}])

    @patch.object(server, "bytexl_get")
    @patch.object(server, "bytexl_post")
    def test_archived_duplicate_is_restored_and_updated_in_place(self, bytexl_post, bytexl_get):
        question = {
            "title": "Question 1",
            "type": "multipleChoice",
            "status": "published",
            "topics": ["new-topic"],
        }
        bytexl_post.side_effect = [
            [{"status": "failed", "message": "Duplicate: question: id: existing-1"}],
            {"status": "success"},
            {"status": "success", "data": {"_id": "existing-1"}},
        ]
        bytexl_get.return_value = {
            "status": "success",
            "data": {
                "_id": "existing-1",
                "title": "Question 1",
                "status": "archived",
                "topics": ["old-topic"],
                "created": "preserved",
            },
        }

        result = asyncio.run(server.assessment_upload({"questions": [question]}))

        bytexl_get.assert_called_once_with("/api/questions/_edit/existing-1")
        self.assertEqual(bytexl_post.call_args_list[1].args, ("/api/questions-vault/restore/existing-1", {}))
        update_path, update_payload = bytexl_post.call_args_list[2].args
        self.assertEqual(update_path, "/api/questions")
        self.assertEqual(update_payload["_id"], "existing-1")
        self.assertEqual(update_payload["topics"], ["new-topic"])
        self.assertEqual(update_payload["created"], "preserved")
        self.assertEqual(result["result"][0]["uploadAction"], "updated")

    @patch.object(server, "bytexl_get")
    @patch.object(server, "bytexl_post")
    def test_duplicate_with_other_validation_error_is_not_updated(self, bytexl_post, bytexl_get):
        failure = {
            "status": "failed",
            "message": "Duplicate: question: id: existing-1, Invalid: subjects: Unknown not found",
        }
        bytexl_post.return_value = [failure]

        result = asyncio.run(server.assessment_upload({"questions": [{"title": "Question 1"}]}))

        bytexl_get.assert_not_called()
        self.assertEqual(result["result"], [failure])

    @patch.object(server, "validate_questions_with_bytexl")
    def test_coding_validation_uses_upstream_batch_validator(self, validate_questions):
        questions = [{"title": "Coding Question", "type": "coding"}]
        validate_questions.return_value = ([{"errors": []}], None)

        result = asyncio.run(server.assessment_validate({"type": "coding", "questions": questions}))

        validate_questions.assert_called_once_with(questions)
        self.assertEqual(result["validationMode"], "bytexl")
        self.assertEqual(result["result"], [{"errors": []}])

    @patch.object(server, "validate_questions_with_bytexl")
    def test_duplicate_validation_error_becomes_update_candidate(self, validate_questions):
        questions = [{"title": "Existing coding question", "type": "coding"}]
        validate_questions.return_value = (
            [
                {
                    "errors": [
                        {
                            "code": "Duplicate",
                            "field": "question",
                            "message": "id: existing-1",
                        }
                    ]
                }
            ],
            None,
        )

        result = asyncio.run(server.assessment_validate({"type": "coding", "questions": questions}))

        self.assertEqual(result["result"][0]["errors"], [])
        self.assertEqual(result["result"][0]["duplicateQuestionId"], "existing-1")
        self.assertEqual(result["result"][0]["uploadAction"], "update")

    @patch.object(server, "validate_questions_with_bytexl")
    def test_non_duplicate_validation_errors_still_block_upload(self, validate_questions):
        questions = [{"title": "Invalid question", "type": "coding"}]
        invalid = {"code": "Invalid", "field": "subjects", "message": "Unknown subject"}
        validate_questions.return_value = ([{"errors": [invalid]}], None)

        result = asyncio.run(server.assessment_validate({"type": "coding", "questions": questions}))

        self.assertEqual(result["result"][0]["errors"], [invalid])

    @patch.object(server, "bytexl_get")
    def test_update_validation_requires_question_id_without_calling_bytexl(self, bytexl_get):
        result = asyncio.run(
            server.assessment_update_validate(
                {"questions": [{"title": "Question 1", "type": "multipleChoice"}]}
            )
        )

        bytexl_get.assert_not_called()
        self.assertEqual(result["created"], 0)
        self.assertIn("questionId is required", result["result"][0]["errors"][0])

    @patch.object(server, "bytexl_get")
    def test_update_validation_resolves_id_and_reports_description_change(self, bytexl_get):
        existing = {
            "_id": "existing-1",
            "title": "Question 1",
            "type": "multipleChoice",
            "description": "Old description",
            "status": "published",
        }
        bytexl_get.return_value = {"status": "success", "data": existing}
        question = {
            "questionId": "existing-1",
            "title": "Question 1",
            "type": "multipleChoice",
            "description": "```python\nprint('new')\n```",
        }

        result = asyncio.run(server.assessment_update_validate({"questions": [question]}))

        bytexl_get.assert_called_once_with("/api/questions/_edit/existing-1")
        row = result["result"][0]
        self.assertEqual(row["uploadAction"], "update")
        self.assertEqual(row["changedFields"], ["description"])
        self.assertEqual(row["errors"], [])
        self.assertTrue(row["expectedRevision"])
        self.assertEqual(result["created"], 0)

    @patch.object(server, "bytexl_post")
    @patch.object(server, "bytexl_get")
    def test_update_endpoint_preserves_id_and_markdown_without_batch_create(self, bytexl_get, bytexl_post):
        existing = {
            "_id": "existing-1",
            "title": "Question 1",
            "type": "multipleChoice",
            "description": "Old description",
            "status": "published",
            "created": "preserved",
        }
        bytexl_get.return_value = {"status": "success", "data": existing}
        bytexl_post.return_value = {"status": "success", "data": {"_id": "existing-1"}}
        markdown = "Before\n\n```python\nprint('new')\n```\n\nAfter"
        question = {
            "questionId": "existing-1",
            "expectedRevision": server.assessment_question_revision(existing),
            "title": "Question 1",
            "type": "multipleChoice",
            "description": markdown,
        }

        result = asyncio.run(server.assessment_update({"confirm": True, "questions": [question]}))

        bytexl_post.assert_called_once()
        update_path, update_payload = bytexl_post.call_args.args
        self.assertEqual(update_path, "/api/questions")
        self.assertEqual(update_payload["_id"], "existing-1")
        self.assertEqual(update_payload["description"], markdown)
        self.assertEqual(update_payload["created"], "preserved")
        self.assertEqual(result["result"][0]["uploadAction"], "updated")
        self.assertEqual(result["created"], 0)

    @patch.object(server, "bytexl_post")
    @patch.object(server, "bytexl_get")
    def test_update_endpoint_blocks_stale_revision(self, bytexl_get, bytexl_post):
        existing = {
            "_id": "existing-1",
            "title": "Question 1",
            "type": "multipleChoice",
            "description": "Current",
            "status": "published",
        }
        bytexl_get.return_value = {"status": "success", "data": existing}
        question = {
            "questionId": "existing-1",
            "expectedRevision": "stale",
            "title": "Question 1",
            "type": "multipleChoice",
            "description": "New",
        }

        result = asyncio.run(server.assessment_update({"confirm": True, "questions": [question]}))

        bytexl_post.assert_not_called()
        self.assertEqual(result["result"][0]["status"], "conflict")
        self.assertEqual(result["created"], 0)

    def test_update_endpoint_requires_explicit_confirmation(self):
        with self.assertRaises(HTTPException) as raised:
            asyncio.run(server.assessment_update({"questions": [{"questionId": "existing-1"}]}))

        self.assertEqual(raised.exception.status_code, 400)
        self.assertIn("confirm", raised.exception.detail)

    def test_candidates_group_by_course_and_unit_and_sort_by_order(self):
        questions = [
            {"_id": "q1", "title": "AI - MCQ 3.2.2", "tags": "Set 2"},
            {"_id": "q2", "title": "AI - MCQ 3.2.1", "tags": "Set 2"},
            {"_id": "q3", "title": "AI - Coding Question 3.2.3", "tags": ["ai", "Set 2"]},
            {"_id": "q4", "title": "AI - MCQ 1.1.1", "tags": "Set 1"},
            {"_id": "q5", "title": "Not a structured title", "tags": "Set 2"},
        ]

        result = server.set_assessment_candidates(questions, [], 2)

        self.assertEqual(result["setQuestionCount"], 4)
        self.assertEqual(result["structuredQuestionCount"], 3)
        self.assertEqual(result["unstructuredQuestionCount"], 1)
        self.assertEqual(len(result["candidates"]), 1)
        candidate = result["candidates"][0]
        self.assertEqual(candidate["course"], "AI")
        self.assertEqual(candidate["unit"], 3)
        self.assertEqual(candidate["title"], "AI - Assessment 3")
        self.assertEqual(candidate["questionIds"], ["q2", "q1", "q3"])
        self.assertTrue(candidate["ready"])
        self.assertIsNone(candidate["existingTest"])
        self.assertEqual(candidate["duration"], 60)

    def test_set_one_and_set_two_produce_distinct_groups_for_same_unit(self):
        questions = [
            {"_id": "q1", "title": "AI - MCQ 3.1.1", "tags": "Set 1"},
            {"_id": "q2", "title": "AI - MCQ 3.2.1", "tags": "Set 2"},
        ]

        set1 = server.set_assessment_candidates(questions, [], 1)
        set2 = server.set_assessment_candidates(questions, [], 2)

        self.assertEqual(len(set1["candidates"]), 1)
        self.assertEqual(len(set2["candidates"]), 1)
        self.assertEqual(set1["candidates"][0]["questionIds"], ["q1"])
        self.assertEqual(set2["candidates"][0]["questionIds"], ["q2"])
        # Set 2 titles are unchanged from before this generalized; Set 1 gets a suffix.
        self.assertEqual(set2["candidates"][0]["title"], "AI - Assessment 3")
        self.assertEqual(set1["candidates"][0]["title"], "AI - Assessment 3 (Set 1)")
        self.assertNotEqual(set1["candidates"][0]["groupKey"], set2["candidates"][0]["groupKey"])

    def test_set_one_matches_real_world_inconsistent_tag_formats(self):
        # ByteXL's actual Set 1 tags vary per course: "python - set 1",
        # "ai - Set 1", "Security and Reliability - Set 1", "cloud security - set 1".
        # None of these are a fixed "<course> - set 1" string, so matching has to
        # be a loose substring search rather than an exact tag comparison.
        questions = [
            {"_id": "q1", "title": "Python - MCQ - 6.1.10", "tags": ["python - set 1"]},
            {"_id": "q2", "title": "System Design - MCQ 8.1.7", "tags": ["Security and Reliability - Set 1"]},
            {"_id": "q3", "title": "Cloud Security - MCQ 11.1.5", "tags": ["cloud security - set 1"]},
        ]

        result = server.set_assessment_candidates(questions, [], 1)

        courses = {c["course"]: c for c in result["candidates"]}
        self.assertEqual(set(courses), {"Python", "System Design", "Cloud Security"})
        self.assertEqual(courses["System Design"]["unit"], 8)
        self.assertEqual(courses["Cloud Security"]["unit"], 11)

    def test_set_two_question_is_not_matched_when_requesting_set_one(self):
        questions = [{"_id": "q1", "title": "AI - MCQ 3.2.1", "tags": "Set 2"}]

        result = server.set_assessment_candidates(questions, [], 1)

        self.assertEqual(result["setQuestionCount"], 0)
        self.assertEqual(result["candidates"], [])

    def test_candidates_endpoint_defaults_to_set_two_and_accepts_set_one(self):
        with patch.object(server, "published_test_items", return_value=[]), \
             patch.object(server, "published_question_items", return_value=[
                 {"_id": "q1", "title": "AI - MCQ 1.2.1", "tags": "Set 2"},
                 {"_id": "q2", "title": "AI - MCQ 1.1.1", "tags": "Set 1"},
             ]):
            default_result = asyncio.run(server.test_assessment_candidates())
            set_one_result = asyncio.run(server.test_assessment_candidates(set="1"))

        self.assertEqual(default_result["set"], 2)
        self.assertEqual(default_result["candidates"][0]["questionIds"], ["q1"])
        self.assertEqual(set_one_result["set"], 1)
        self.assertEqual(set_one_result["candidates"][0]["questionIds"], ["q2"])

    def test_candidates_endpoint_rejects_invalid_set(self):
        with self.assertRaises(HTTPException) as raised:
            asyncio.run(server.test_assessment_candidates(set="3"))

        self.assertEqual(raised.exception.status_code, 400)

    def test_candidates_flag_duplicate_order_and_existing_test(self):
        questions = [
            {"_id": "q1", "title": "AI - MCQ 2.2.1", "tags": "Set 2"},
            {"_id": "q2", "title": "AI - MCQ 2.2.1", "tags": "Set 2"},
        ]
        tests = [{"_id": "test-9", "title": "AI - Assessment 2"}]

        result = server.set_assessment_candidates(questions, tests, 2)

        candidate = result["candidates"][0]
        self.assertFalse(candidate["ready"])
        self.assertIn("Duplicate question numbers: 1", candidate["issues"][0])
        self.assertEqual(candidate["existingTest"]["_id"], "test-9")
        self.assertEqual(result["existingCount"], 1)
        self.assertEqual(result["readyCount"], 0)

    def test_candidates_match_existing_test_with_version_tag(self):
        questions = [{"_id": "q1", "title": "System Design - MCQ 1.2.1", "tags": "Set 2"}]
        tests = [{"_id": "test-1", "title": "System Design (v1) – Assessment 1"}]

        result = server.set_assessment_candidates(questions, tests, 2)

        candidate = result["candidates"][0]
        self.assertEqual(candidate["existingTest"]["_id"], "test-1")
        self.assertEqual(result["existingCount"], 1)
        self.assertEqual(result["readyCount"], 0)

    @patch.object(server, "bytexl_get")
    def test_candidates_match_existing_test_by_question_ids_when_titles_differ(self, bytexl_get):
        questions = [{"_id": "q1", "title": "Introduction to Artificial Intelligence - MCQ 6.2.1", "tags": "Set 2"}]
        tests = [
            {
                "_id": "test-77",
                "title": "Introduction to AI - Assessment 6",
                "testIntent": "standardizedAssessment",
                "questionsCount": 1,
            }
        ]
        bytexl_get.return_value = {"data": {"questions": [{"_id": "q1"}]}}

        result = server.set_assessment_candidates(questions, tests, 2)

        candidate = result["candidates"][0]
        self.assertEqual(candidate["existingTest"]["_id"], "test-77")
        bytexl_get.assert_called_once_with("/api/tests/test-77")

    @patch.object(server, "bytexl_get")
    def test_candidates_stay_ready_when_question_ids_do_not_match(self, bytexl_get):
        questions = [{"_id": "q1", "title": "New Course - MCQ 1.2.1", "tags": "Set 2"}]
        tests = [{"_id": "test-1", "title": "Unrelated Test", "testIntent": "standardizedAssessment", "questionsCount": 1}]
        bytexl_get.return_value = {"data": {"questions": [{"_id": "different-question"}]}}

        result = server.set_assessment_candidates(questions, tests, 2)

        candidate = result["candidates"][0]
        self.assertIsNone(candidate["existingTest"])
        self.assertTrue(candidate["ready"])

    @patch.object(server, "bytexl_get")
    def test_question_id_fallback_skips_non_standardized_and_mismatched_counts(self, bytexl_get):
        questions = [{"_id": "q1", "title": "New Course - MCQ 1.2.1", "tags": "Set 2"}]
        tests = [
            {"_id": "test-1", "title": "Other", "testIntent": "practice", "questionsCount": 1},
            {"_id": "test-2", "title": "Other2", "testIntent": "standardizedAssessment", "questionsCount": 5},
        ]

        result = server.set_assessment_candidates(questions, tests, 2)

        bytexl_get.assert_not_called()
        self.assertIsNone(result["candidates"][0]["existingTest"])

    @patch.object(server, "published_test_items", return_value=[])
    @patch.object(server, "published_question_items")
    def test_candidates_endpoint_returns_discovery(self, published_questions, _published_tests):
        published_questions.return_value = [{"_id": "q1", "title": "AI - MCQ 1.2.1", "tags": "Set 2"}]

        result = asyncio.run(server.test_assessment_candidates())

        self.assertEqual(result["status"], "success")
        self.assertEqual(result["candidateCount"], 1)

    @patch.object(server, "bytexl_post")
    @patch.object(server, "published_test_items", return_value=[])
    @patch.object(server, "published_question_items")
    def test_create_builds_standardized_test_for_selected_group(
        self, published_questions, _published_tests, bytexl_post
    ):
        published_questions.return_value = [
            {"_id": "q1", "title": "AI - MCQ 1.2.2", "tags": "Set 2"},
            {"_id": "q2", "title": "AI - MCQ 1.2.1", "tags": "Set 2"},
        ]
        bytexl_post.return_value = {"_id": "test-1", "title": "AI - Assessment 1"}
        group_key = server.assessment_group_key("AI", 1, 2)

        result = asyncio.run(server.test_assessment_create({"confirm": True, "groupKeys": [group_key]}))

        bytexl_post.assert_called_once()
        path, test_payload = bytexl_post.call_args.args
        self.assertEqual(path, "/api/tests")
        self.assertEqual(test_payload["questions"], ["q2", "q1"])
        self.assertEqual(test_payload["testIntent"], "standardizedAssessment")
        self.assertEqual(test_payload["timeLimit"], 30)
        self.assertEqual(result["createdCount"], 1)
        self.assertEqual(result["failedCount"], 0)
        self.assertIn("/tests/_edit/test-1/ai-assessment-1", result["results"][0]["editUrl"])

    @patch.object(server, "bytexl_post")
    @patch.object(server, "published_test_items", return_value=[])
    @patch.object(server, "published_question_items")
    def test_create_applies_title_and_duration_overrides(
        self, published_questions, _published_tests, bytexl_post
    ):
        published_questions.return_value = [{"_id": "q1", "title": "AI - MCQ 1.2.1", "tags": "Set 2"}]
        bytexl_post.return_value = {"_id": "test-1", "title": "Custom Title"}
        group_key = server.assessment_group_key("AI", 1, 2)

        result = asyncio.run(
            server.test_assessment_create(
                {
                    "confirm": True,
                    "groupKeys": [group_key],
                    "overrides": {group_key: {"title": "  Custom Title  ", "duration": 45}},
                }
            )
        )

        path, test_payload = bytexl_post.call_args.args
        self.assertEqual(test_payload["title"], "Custom Title")
        self.assertEqual(test_payload["timeLimit"], 45)
        self.assertEqual(result["results"][0]["title"], "Custom Title")

    @patch.object(server, "published_test_items", return_value=[])
    @patch.object(server, "published_question_items")
    def test_create_rejects_blank_title_override(self, published_questions, _published_tests):
        published_questions.return_value = [{"_id": "q1", "title": "AI - MCQ 1.2.1", "tags": "Set 2"}]
        group_key = server.assessment_group_key("AI", 1, 2)

        with self.assertRaises(HTTPException) as raised:
            asyncio.run(
                server.test_assessment_create(
                    {"confirm": True, "groupKeys": [group_key], "overrides": {group_key: {"title": "   "}}}
                )
            )

        self.assertEqual(raised.exception.status_code, 400)

    @patch.object(server, "published_test_items", return_value=[])
    @patch.object(server, "published_question_items")
    def test_create_rejects_out_of_range_duration_override(self, published_questions, _published_tests):
        published_questions.return_value = [{"_id": "q1", "title": "AI - MCQ 1.2.1", "tags": "Set 2"}]
        group_key = server.assessment_group_key("AI", 1, 2)

        with self.assertRaises(HTTPException) as raised:
            asyncio.run(
                server.test_assessment_create(
                    {"confirm": True, "groupKeys": [group_key], "overrides": {group_key: {"duration": 5000}}}
                )
            )

        self.assertEqual(raised.exception.status_code, 400)

    @patch.object(server, "published_test_items", return_value=[{"_id": "test-9", "title": "AI - Assessment 1"}])
    @patch.object(server, "published_question_items")
    def test_create_rejects_group_that_already_has_a_test(self, published_questions, _published_tests):
        published_questions.return_value = [{"_id": "q1", "title": "AI - MCQ 1.2.1", "tags": "Set 2"}]
        group_key = server.assessment_group_key("AI", 1, 2)

        with self.assertRaises(HTTPException) as raised:
            asyncio.run(server.test_assessment_create({"confirm": True, "groupKeys": [group_key]}))

        self.assertEqual(raised.exception.status_code, 409)

    def test_create_requires_confirmation(self):
        with self.assertRaises(HTTPException) as raised:
            asyncio.run(server.test_assessment_create({"groupKeys": ["anything"]}))

        self.assertEqual(raised.exception.status_code, 400)
        self.assertIn("confirm", raised.exception.detail)

    def test_create_rejects_empty_group_selection(self):
        with self.assertRaises(HTTPException) as raised:
            asyncio.run(server.test_assessment_create({"confirm": True, "groupKeys": []}))

        self.assertEqual(raised.exception.status_code, 400)

    def test_blueprint_round_robin_spreads_across_merged_topics(self):
        pool = [
            {"_id": f"oop-{i}", "type": "multipleChoice", "subjects": ["python"], "tags": ["python - set 2"], "topics": ["oop"]}
            for i in range(5)
        ] + [
            {"_id": f"mod-{i}", "type": "multipleChoice", "subjects": ["python"], "tags": ["python - set 2"], "topics": ["modules"]}
            for i in range(2)
        ]

        row = server.resolve_blueprint_row(
            pool,
            {"title": "Objects and Modules", "topics": ["oop", "modules"], "mcqCount": 4, "codingCount": 0, "duration": 60},
            [],
        )

        self.assertTrue(row["ready"])
        self.assertEqual(row["mcqSelectedCount"], 4)
        selected_ids = row["questionIds"]
        self.assertIn("oop-0", selected_ids)
        self.assertIn("mod-0", selected_ids)
        self.assertIn("mod-1", selected_ids)

    def test_blueprint_row_filters_by_difficulty(self):
        pool = [
            {"_id": "e1", "type": "multipleChoice", "subjects": ["python"], "tags": ["python - set 2"], "topics": ["strings"], "difficulty": "easy"},
            {"_id": "e2", "type": "multipleChoice", "subjects": ["python"], "tags": ["python - set 2"], "topics": ["strings"], "difficulty": "easy"},
            {"_id": "m1", "type": "multipleChoice", "subjects": ["python"], "tags": ["python - set 2"], "topics": ["strings"], "difficulty": "medium"},
            {"_id": "h1", "type": "multipleChoice", "subjects": ["python"], "tags": ["python - set 2"], "topics": ["strings"], "difficulty": "hard"},
        ]

        row = server.resolve_blueprint_row(
            pool,
            {"title": "Strings", "topics": ["strings"], "mcqCount": 2, "codingCount": 0, "duration": 60, "difficulty": "easy"},
            [],
        )

        self.assertTrue(row["ready"])
        self.assertEqual(row["difficulty"], ["easy"])
        self.assertEqual(row["mcqAvailable"], 2)
        self.assertEqual(sorted(row["questionIds"]), ["e1", "e2"])

    def test_blueprint_row_accepts_multiple_difficulties(self):
        pool = [
            {"_id": "e1", "type": "coding", "subjects": ["python"], "tags": ["python - set 2"], "topics": ["strings"], "difficulty": "easy"},
            {"_id": "m1", "type": "coding", "subjects": ["python"], "tags": ["python - set 2"], "topics": ["strings"], "difficulty": "medium"},
            {"_id": "h1", "type": "coding", "subjects": ["python"], "tags": ["python - set 2"], "topics": ["strings"], "difficulty": "hard"},
        ]

        row = server.resolve_blueprint_row(
            pool,
            {"title": "Strings", "topics": ["strings"], "mcqCount": 0, "codingCount": 3, "duration": 60, "difficulty": ["easy", "medium"]},
            [],
        )

        self.assertFalse(row["ready"])
        self.assertEqual(row["codingAvailable"], 2)
        self.assertIn("difficulty easy/medium", row["issues"][0])

    def test_blueprint_row_defaults_test_intent_and_lab_mode(self):
        pool = [{"_id": "q1", "type": "multipleChoice", "subjects": ["rdbms"], "tags": ["RDBMS-Set 1"], "topics": ["what-is-a-database"]}]

        row = server.resolve_blueprint_row(
            pool, {"title": "x", "topics": ["what-is-a-database"], "mcqCount": 1, "codingCount": 0, "duration": 30}, []
        )

        self.assertEqual(row["testIntent"], "standardizedAssessment")
        self.assertFalse(row["labMode"])

    def test_blueprint_row_supports_quiz_intent_with_zero_duration(self):
        pool = [{"_id": "q1", "type": "multipleChoice", "subjects": ["rdbms"], "tags": ["RDBMS-Set 1"], "topics": ["what-is-a-database"]}]

        row = server.resolve_blueprint_row(
            pool,
            {"title": "RDBMS - Quiz - What is a Database?", "topics": ["what-is-a-database"], "mcqCount": 1, "codingCount": 0, "duration": 0, "testIntent": "quiz"},
            [],
        )

        # duration=0 must stay 0, not silently fall back to the 30-minute default.
        self.assertEqual(row["duration"], 0)
        self.assertEqual(row["testIntent"], "quiz")
        self.assertTrue(row["labMode"])

    def test_blueprint_row_rejects_unknown_test_intent(self):
        pool = [{"_id": "q1", "type": "multipleChoice", "subjects": ["rdbms"], "tags": ["RDBMS-Set 1"], "topics": ["what-is-a-database"]}]

        with self.assertRaises(HTTPException) as raised:
            server.resolve_blueprint_row(
                pool, {"title": "x", "topics": ["what-is-a-database"], "mcqCount": 1, "codingCount": 0, "testIntent": "nonsense"}, []
            )

        self.assertEqual(raised.exception.status_code, 400)

    def test_blueprint_row_matches_existing_quiz_by_question_ids(self):
        pool = [{"_id": "q1", "type": "multipleChoice", "subjects": ["rdbms"], "tags": ["RDBMS-Set 1"], "topics": ["what-is-a-database"]}]
        tests = [{"_id": "test-1", "title": "RDBMS - Quiz - What is a Database?", "testIntent": "quiz", "questionsCount": 1}]

        with patch.object(server, "fetch_test_question_ids", return_value=frozenset({"q1"})):
            row = server.resolve_blueprint_row(
                pool,
                {"title": "RDBMS - Quiz - What is a Database?", "topics": ["what-is-a-database"], "mcqCount": 1, "codingCount": 0, "duration": 0, "testIntent": "quiz"},
                tests,
            )

        self.assertFalse(row["ready"])
        self.assertEqual(row["existingTest"]["_id"], "test-1")

    def test_blueprint_row_flags_shortfall_when_pool_too_small(self):
        pool = [
            {"_id": "intro-1", "type": "multipleChoice", "subjects": ["python"], "tags": ["python - set 2"], "topics": ["introduction-to-programming"]},
        ]

        row = server.resolve_blueprint_row(
            pool,
            {"title": "Programming Foundations", "topics": ["introduction-to-programming"], "mcqCount": 20, "codingCount": 2, "duration": 30},
            [],
        )

        self.assertFalse(row["ready"])
        self.assertEqual(row["mcqAvailable"], 1)
        self.assertEqual(row["codingAvailable"], 0)
        self.assertEqual(len(row["issues"]), 2)

    def test_blueprint_row_matches_existing_test_by_question_ids(self):
        pool = [
            {"_id": "q1", "type": "multipleChoice", "subjects": ["python"], "tags": ["python - set 2"], "topics": ["strings"]},
        ]
        tests = [{"_id": "test-1", "title": "Strings Basics", "testIntent": "standardizedAssessment", "questionsCount": 1}]

        with patch.object(server, "fetch_test_question_ids", return_value=frozenset({"q1"})):
            row = server.resolve_blueprint_row(
                pool,
                {"title": "Strings and Text Processing", "topics": ["strings"], "mcqCount": 1, "codingCount": 0, "duration": 60},
                tests,
            )

        self.assertFalse(row["ready"])
        self.assertEqual(row["existingTest"]["_id"], "test-1")

    @patch.object(server, "published_test_items", return_value=[])
    @patch.object(server, "published_question_items")
    def test_blueprint_preview_endpoint_resolves_rows(self, published_questions, _published_tests):
        published_questions.return_value = [
            {"_id": "q1", "type": "multipleChoice", "subjects": ["python"], "tags": ["python - set 2"], "topics": ["strings"]},
            {"_id": "q2", "type": "coding", "subjects": ["python"], "tags": ["python - set 2"], "topics": ["strings"]},
        ]

        result = asyncio.run(
            server.test_assessment_blueprint_preview(
                {"subject": "python", "rows": [{"title": "Strings", "topics": ["strings"], "mcqCount": 1, "codingCount": 1, "duration": 60}]}
            )
        )

        self.assertEqual(result["status"], "success")
        self.assertEqual(result["set"], 2)
        self.assertEqual(result["poolSize"], 2)
        self.assertEqual(result["readyCount"], 1)
        self.assertEqual(sorted(result["rows"][0]["questionIds"]), ["q1", "q2"])

    @patch.object(server, "published_test_items", return_value=[])
    @patch.object(server, "published_question_items")
    def test_blueprint_preview_endpoint_respects_set_one(self, published_questions, _published_tests):
        published_questions.return_value = [
            {"_id": "q1", "type": "multipleChoice", "subjects": ["python"], "tags": ["python - set 1"], "topics": ["strings"]},
            {"_id": "q2", "type": "multipleChoice", "subjects": ["python"], "tags": ["python - set 2"], "topics": ["strings"]},
        ]

        result = asyncio.run(
            server.test_assessment_blueprint_preview(
                {"subject": "python", "set": 1, "rows": [{"title": "Strings", "topics": ["strings"], "mcqCount": 1, "codingCount": 0, "duration": 60}]}
            )
        )

        self.assertEqual(result["set"], 1)
        self.assertEqual(result["poolSize"], 1)
        self.assertEqual(result["rows"][0]["questionIds"], ["q1"])

    @patch.object(server, "bytexl_post")
    @patch.object(server, "published_test_items", return_value=[])
    @patch.object(server, "published_question_items")
    def test_blueprint_create_creates_test_from_selected_questions(self, published_questions, _published_tests, bytexl_post):
        published_questions.return_value = [
            {"_id": "q1", "type": "multipleChoice", "subjects": ["python"], "tags": ["python - set 2"], "topics": ["strings"]},
            {"_id": "q2", "type": "coding", "subjects": ["python"], "tags": ["python - set 2"], "topics": ["strings"]},
        ]
        bytexl_post.return_value = {"_id": "test-1", "title": "Strings"}

        result = asyncio.run(
            server.test_assessment_blueprint_create(
                {
                    "confirm": True,
                    "subject": "python",
                    "rows": [{"title": "Strings", "topics": ["strings"], "mcqCount": 1, "codingCount": 1, "duration": 60}],
                }
            )
        )

        bytexl_post.assert_called_once()
        path, test_payload = bytexl_post.call_args.args
        self.assertEqual(path, "/api/tests")
        self.assertEqual(sorted(test_payload["questions"]), ["q1", "q2"])
        self.assertEqual(test_payload["timeLimit"], 60)
        self.assertEqual(test_payload["testIntent"], "standardizedAssessment")
        self.assertFalse(test_payload["labMode"])
        self.assertEqual(result["createdCount"], 1)

    @patch.object(server, "bytexl_post")
    @patch.object(server, "published_test_items", return_value=[])
    @patch.object(server, "published_question_items")
    def test_blueprint_create_builds_quiz_payload_with_zero_duration(self, published_questions, _published_tests, bytexl_post):
        published_questions.return_value = [
            {"_id": "q1", "type": "multipleChoice", "subjects": ["rdbms"], "tags": ["RDBMS-Set 1"], "topics": ["what-is-a-database"]},
        ]
        bytexl_post.return_value = {"_id": "test-1", "title": "RDBMS - Quiz - What is a Database?"}

        result = asyncio.run(
            server.test_assessment_blueprint_create(
                {
                    "confirm": True,
                    "subject": "rdbms",
                    "set": 1,
                    "rows": [
                        {
                            "title": "RDBMS - Quiz - What is a Database?",
                            "topics": ["what-is-a-database"],
                            "mcqCount": 1,
                            "codingCount": 0,
                            "duration": 0,
                            "testIntent": "quiz",
                        }
                    ],
                }
            )
        )

        path, test_payload = bytexl_post.call_args.args
        self.assertEqual(test_payload["timeLimit"], 0)
        self.assertEqual(test_payload["testIntent"], "quiz")
        self.assertTrue(test_payload["labMode"])
        self.assertEqual(result["createdCount"], 1)

    @patch.object(server, "published_test_items", return_value=[])
    @patch.object(server, "published_question_items")
    def test_blueprint_create_rejects_row_with_shortfall(self, published_questions, _published_tests):
        published_questions.return_value = [
            {"_id": "q1", "type": "multipleChoice", "subjects": ["python"], "tags": ["python - set 2"], "topics": ["strings"]},
        ]

        with self.assertRaises(HTTPException) as raised:
            asyncio.run(
                server.test_assessment_blueprint_create(
                    {
                        "confirm": True,
                        "subject": "python",
                        "rows": [{"title": "Strings", "topics": ["strings"], "mcqCount": 5, "codingCount": 0, "duration": 60}],
                    }
                )
            )

        self.assertEqual(raised.exception.status_code, 409)

    def test_blueprint_create_requires_confirmation(self):
        with self.assertRaises(HTTPException) as raised:
            asyncio.run(server.test_assessment_blueprint_create({"subject": "python", "rows": [{"title": "x"}]}))

        self.assertEqual(raised.exception.status_code, 400)
        self.assertIn("confirm", raised.exception.detail)


if __name__ == "__main__":
    unittest.main()
