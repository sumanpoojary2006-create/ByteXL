"""Workbook validation must identify the sheet or missing source file."""
import io
import zipfile
from pathlib import Path
from openpyxl import load_workbook
from course_package import parse


def test_invalid_workbooks():
    source = Path(__file__).resolve().parents[1] / 'packages/full.zip'
    for kind, expected in [('answer','MCQs row 2'), ('header','MCQs sheet: missing columns'), ('file','pending')]:
        output = io.BytesIO()
        with zipfile.ZipFile(source) as old, zipfile.ZipFile(output,'w') as new:
            for name in old.namelist():
                data = old.read(name)
                if name == 'course.xlsx':
                    book = load_workbook(io.BytesIO(data))
                    headers = [c.value for c in book['MCQs'][1]]
                    if kind == 'answer': book['MCQs'].cell(2,headers.index('answer')+1).value='Invalid'
                    if kind == 'header': book['MCQs'].cell(1,headers.index('answer')+1).value='wrongHeader'
                    if kind == 'file':
                        headers = [c.value for c in book['Course outline'][1]]
                        book['Course outline'].cell(2,headers.index('markdownPath')+1).value='missing.md'
                    content = io.BytesIO();book.save(content);data=content.getvalue()
                new.writestr(name,data)
        if kind == 'file':
            manifest = parse(output.getvalue())[0]
            assert manifest['pendingLessons'][0]['path'] == 'missing.md'
            continue
        try: parse(output.getvalue())
        except ValueError as error: assert expected in str(error), str(error)
        else: raise AssertionError(kind+' was accepted')
