"""Exercise the package workflow with the ByteXL and media services in memory."""
import asyncio
import io
import itertools
from pathlib import Path
from unittest.mock import patch
from contextlib import ExitStack
from starlette.datastructures import UploadFile

import server


def test_full_and_independent_packages():
    ids = itertools.count()
    product = {"_id":"sample","title":"Sample","contentSections":[]}
    pages, questions, tests, courses = {}, {}, {}, {}
    def store(table, obj):
        obj = {**obj,"_id":obj.get("_id") or str(next(ids))}
        table[obj["_id"]] = obj
        return obj
    def post(path, payload):
        if path.startswith("/api/metadata/bulk"):
            assert payload["rows"][0]["subject"] == "python-workflow-sample"
            return {}
        if path == "/api/questions/batch":
            return [store(questions,q) for q in payload]
        assert path == "/api/tests"
        return store(tests,payload)
    async def editor(payload):
        assert payload["language"]=="python"
        return {"embedUrl":"https://onecompiler.example/embed/python/sample"}
    def run(kind):
        path=Path(__file__).resolve().parents[1]/"packages"/(kind+".zip")
        upload=UploadFile(io.BytesIO(path.read_bytes()),filename=path.name)
        return asyncio.run(server.package_run(upload,"sample" if kind in ("reading","course","full") else ""))["completed"]
    with ExitStack() as stack:
        replacements=dict(get_upload_token=lambda:"fixture", get_bytexl_id=lambda:str(next(ids)),
            upload_to_s3=lambda name,*args:"https://media.example/"+name,create_onecompiler_workspace=editor,
            fetch_content=lambda _:product,save_content=lambda obj:obj,save_content_page=lambda obj:store(pages,obj),
            bytexl_post=post,published_test_items=lambda:list(tests.values()),published_question_items=lambda:list(questions.values()),published_questions_by_id=lambda ids:[questions[i] for i in ids if i in questions],published_tests_cached=lambda:list(tests.values()),published_questions_named=lambda titles:[q for q in questions.values() if q.get('title') in titles],courses_cached=lambda:list(courses.values()),clear_list_cache=lambda:None,
            fetch_test_question_ids=lambda key:set(tests[key]["questions"]),bytexl_get=lambda path:list(courses.values()),
            bytexl_courses_save=lambda obj:store(courses,obj),bytexl_courses_get=lambda key:courses[key])
        for key,value in replacements.items():
            stack.enter_context(patch.object(server,key,value))
        for kinds in (["full"],["questions","tests","reading","course"]):
            product["contentSections"].clear()
            for table in (pages,questions,tests,courses):table.clear()
            for kind in kinds:
                assert run(kind)
                if kind=="questions":assert not pages and not tests and not courses
            assert len(questions)==4 and len(tests)==3 and len(pages)==1 and len(courses)==1
            md=next(iter(pages.values()))["markdown"]
            assert "<iframe" in md and "https://media.example/" in md
            lessons=next(iter(courses.values()))["modules"][0]["topics"][0]["subTopics"]
            assert [x["topicType"] for x in lessons]==["readingMaterial","challenge","challenge"]
            assert [item["title"] for item in lessons[1:]] == ["Quiz - Comments and Readable Code", "Lab - Comments and Readable Code"]
            assert all(item["data"] in tests for item in lessons[1:])


def test_only_the_ticked_parts_are_sent():
    ids = itertools.count()
    product = {"_id":"sample","title":"Sample","contentSections":[]}
    pages, questions, tests, courses = {}, {}, {}, {}
    def store(table, obj):
        obj = {**obj,"_id":obj.get("_id") or str(next(ids))}
        table[obj["_id"]] = obj
        return obj
    def post(path, payload):
        if path.startswith("/api/metadata/bulk"):
            return {}
        if path == "/api/questions/batch":
            return [store(questions,q) for q in payload]
        return store(tests,payload)
    async def editor(payload):
        return {"embedUrl":"https://onecompiler.example/embed/python/sample"}
    def run(stages):
        path=Path(__file__).resolve().parents[1]/"packages"/"full.zip"
        upload=UploadFile(io.BytesIO(path.read_bytes()),filename=path.name)
        return asyncio.run(server.package_run(upload,"sample",stages))["completed"]
    with ExitStack() as stack:
        replacements=dict(get_upload_token=lambda:"fixture", get_bytexl_id=lambda:str(next(ids)),
            upload_to_s3=lambda name,*args:"https://media.example/"+name,create_onecompiler_workspace=editor,
            fetch_content=lambda _:product,save_content=lambda obj:obj,save_content_page=lambda obj:store(pages,obj),
            bytexl_post=post,published_test_items=lambda:list(tests.values()),published_question_items=lambda:list(questions.values()),published_questions_by_id=lambda ids:[questions[i] for i in ids if i in questions],published_tests_cached=lambda:list(tests.values()),published_questions_named=lambda titles:[q for q in questions.values() if q.get('title') in titles],courses_cached=lambda:list(courses.values()),clear_list_cache=lambda:None,
            fetch_test_question_ids=lambda key:set(tests[key]["questions"]),bytexl_get=lambda path:list(courses.values()),
            bytexl_courses_save=lambda obj:store(courses,obj),bytexl_courses_get=lambda key:courses[key])
        for key,value in replacements.items():
            stack.enter_context(patch.object(server,key,value))
        assert run("reading")
        assert len(pages)==1 and not questions and not tests and not courses      # readings alone: nothing else is touched
        assert run("questions")
        assert len(questions)==4 and not tests and not courses                    # then the questions alone
        assert run("tests,course")
        assert len(tests)==3 and len(courses)==1                                  # the rest, once the earlier parts are on the platform
        assert len(pages)==1                                                       # the reading was not written a second time
