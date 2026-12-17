"""Pictures with a space in their name, and the saved question index that makes a ZIP check fast."""
import io
import time
import zipfile
from unittest.mock import patch

import course_package as cp
import server


def make_zip(files):
    out = io.BytesIO()
    with zipfile.ZipFile(out, "w") as z:
        for name, data in files.items():
            z.writestr(name, data)
    return out.getvalue()


def test_a_picture_with_a_space_in_its_name_is_found_and_sent():
    md = "# Adders\n\n![3.2.1 img1](images/3-2-3.2.1 img1.svg)\n\n![x](images/plain.png \"A title\")\n"
    raw = make_zip({"reading/U1/03.02 Adders.md": md, "reading/U1/images/3-2-3.2.1 img1.svg": "<svg/>", "reading/U1/images/plain.png": "png",
                    "reading/U1/images/unused.png": "png", "reading/U1/04.md": "no pictures"})
    assert cp.lesson_image_refs(md) == ["images/3-2-3.2.1 img1.svg", "images/plain.png"]
    names = set(zipfile.ZipFile(io.BytesIO(raw)).namelist())
    assert cp.missing_images(names, "reading/U1/03.02 Adders.md", md) == []
    kept = set(zipfile.ZipFile(io.BytesIO(cp.reduced_zip(raw, {"reading/U1/03.02 Adders.md"}))).namelist())
    assert kept == {"reading/U1/03.02 Adders.md", "reading/U1/images/3-2-3.2.1 img1.svg", "reading/U1/images/plain.png"}   # both pictures go, the unused one stays behind


def test_a_picture_that_is_not_in_the_zip_is_named():
    md = "![a](images/gone.png)\n![b](https://x.test/ok.png)"
    names = {"reading/U1/a.md", "reading/U1/images/other.png"}
    assert cp.missing_images(names, "reading/U1/a.md", md) == ["images/gone.png"]      # a web address is not a missing file


def test_the_question_index_answers_by_title_and_id_and_learns_new_questions():
    items = [{"_id": "a1", "title": "Q one", "type": "multipleChoice", "tags": ["Set 1"], "status": "published", "description": "x" * 1000},
             {"_id": "a2", "title": "Q two", "type": "coding", "tags": [], "status": "published"},
             {"_id": "a3", "title": "Q two", "type": "coding", "tags": [], "status": "published"}]
    server._QI.update(at=0.0, title={}, dups=set(), id={})
    with patch.object(server, "bytexl_stream_large", lambda path: iter(items)):
        found = server.published_questions_named(["Q one", "Q two", "Q missing"])
    assert [q["_id"] for q in found] == ["a1", "a3", "a3"]                  # a title used twice comes back twice, so the caller treats it as ambiguous
    assert found[0] == {"_id": "a1", "title": "Q one", "type": "multipleChoice", "tags": ["Set 1"], "status": "published"}   # slim: no description kept
    assert [q["_id"] for q in server.published_questions_by_id(["a2", "zz"])] == ["a2"]
    server.question_index_add({"_id": "n1", "title": "Brand new", "type": "multipleChoice", "tags": []})
    started = time.time()
    assert [q["_id"] for q in server.published_questions_named(["Brand new"])] == ["n1"]     # known at once, without reading ByteXL again
    assert time.time() - started < 0.2
    server._QI.update(at=0.0, title={}, dups=set(), id={})


def test_a_lesson_already_in_the_series_is_replaced_even_when_its_unit_was_named_differently():
    series = {"_id": "s1", "title": "demo", "contentSections": [
        {"_id": "old", "title": "Unit 1", "contentPages": [{"_id": "p1", "title": "Binary Numbers and Number Systems"}, {"_id": "p2", "title": "Octal and Hexadecimal Numbers"}]}]}
    records = server.markdown_records([
        {"path": "reading/01 - Unit I - Data Representation/01.01 - Binary Numbers and Number Systems.md", "markdown": "# a"},
        {"path": "reading/01 - Unit I - Data Representation/01.02 - Octal and Hexadecimal Numbers.md", "markdown": "# b"},
        {"path": "reading/02 - Unit II - Digital Logic/02.01 - Brand New Lesson.md", "markdown": "# c"}])
    plan = server.build_upload_plan(series, records, True)
    by_title = {i["topicTitle"]: i for i in plan["items"]}
    assert (plan["updates"], plan["creates"]) == (2, 1)                              # the two lessons that exist are replaced, not made again
    assert {by_title[t]["pageId"] for t in by_title if by_title[t]["pageAction"] == "update"} == {"p1", "p2"}
    assert all(by_title[t]["sectionId"] == "old" for t in by_title if by_title[t]["pageAction"] == "update")      # in the unit where they already are
    assert [i["pageAction"] for i in plan["items"] if "Brand New" in i["topicTitle"]] == ["create"]


def test_the_same_lesson_in_two_units_is_updated_in_the_closer_one():
    series = {"_id": "s1", "title": "demo", "contentSections": [
        {"_id": "old", "title": "Unit 1", "contentPages": [{"_id": "p1", "title": "Binary Numbers"}]},
        {"_id": "new", "title": "01 - Unit I - Data Representation", "contentPages": [{"_id": "p9", "title": "Binary Numbers"}]}]}
    records = server.markdown_records([{"path": "reading/01 - Unit I - Data Representation/01.01 - Binary Numbers.md", "markdown": "# a"}])
    plan = server.build_upload_plan(series, records, True)
    assert [(i["sectionId"], i["pageId"]) for i in plan["items"]] == [("new", "p9")]
