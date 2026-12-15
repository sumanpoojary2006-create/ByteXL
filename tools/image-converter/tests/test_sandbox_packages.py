import asyncio
import importlib.util
import sys
import unittest
from pathlib import Path

from fastapi import HTTPException


SERVER_PATH = Path(__file__).parents[1] / "server.py"
SPEC = importlib.util.spec_from_file_location("sandbox_packages_server", SERVER_PATH)
server = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = server
SPEC.loader.exec_module(server)


class ImportRootTests(unittest.TestCase):
    def test_collects_roots_from_both_import_forms(self):
        code = "import json\nfrom fastapi import FastAPI\nimport os, sys\n"

        self.assertEqual(server.python_import_roots(code), ["json", "fastapi", "os", "sys"])

    def test_uses_the_root_package_of_a_dotted_import(self):
        code = "from fastapi.testclient import TestClient\nimport os.path\n"

        self.assertEqual(server.python_import_roots(code), ["fastapi", "os"])

    def test_ignores_aliases_comments_and_indented_imports(self):
        code = "import numpy as np  # analysis\ndef load():\n    import fastapi\n"

        self.assertEqual(server.python_import_roots(code), ["numpy"])


class MissingPackageTests(unittest.TestCase):
    def test_stdlib_only_snippet_can_run_in_the_sandbox(self):
        code = "import json\nimport secrets\nprint(json.dumps({'ok': True}))\n"

        self.assertEqual(server.missing_sandbox_packages("python", code), [])

    def test_preinstalled_packages_are_allowed(self):
        self.assertEqual(server.missing_sandbox_packages("python", "import requests\n"), [])

    def test_a_package_with_no_shim_is_reported_as_unavailable(self):
        code = "import streamlit as st\nimport httpx\n"

        self.assertEqual(
            server.missing_sandbox_packages("python", code), ["streamlit", "httpx"]
        )

    def test_non_python_languages_are_not_screened(self):
        self.assertEqual(server.missing_sandbox_packages("mysql", "SELECT 1;"), [])

    def test_shimmed_packages_count_as_available(self):
        code = "from fastapi import FastAPI\nfrom pydantic import BaseModel\n"

        self.assertEqual(server.missing_sandbox_packages("python", code), [])

    def test_the_shim_is_shipped_only_when_it_is_imported(self):
        shipped = server.sandbox_shim_files("from fastapi import FastAPI\n")

        self.assertEqual([f["name"] for f in shipped], ["pydantic.py", "fastapi.py"])
        self.assertEqual(server.sandbox_shim_files("import json\n"), [])

    def test_a_pydantic_only_snippet_ships_just_that_shim(self):
        shipped = server.sandbox_shim_files("from pydantic import BaseModel\n")

        self.assertEqual([f["name"] for f in shipped], ["pydantic.py"])

    def test_a_module_shipped_beside_the_snippet_counts_as_available(self):
        code = "import helpers\nfrom catalogue.books import titles\n"

        self.assertEqual(
            server.missing_sandbox_packages("python", code, ["helpers.py", "catalogue/books.py"]),
            [],
        )


class ShellCommandTests(unittest.TestCase):
    def test_reads_the_command_from_each_statement(self):
        code = "mkdir demo\ncd demo && echo ready\ncat notes.txt | grep total\n"

        self.assertEqual(
            server.shell_command_names(code), ["mkdir", "echo", "cat", "grep"]
        )

    def test_skips_assignments_and_sudo_prefixes(self):
        code = "COUNT=3 echo hi\nsudo rm -rf build\n"

        self.assertEqual(server.shell_command_names(code), ["echo", "rm"])

    def test_coreutils_pipeline_stays_runnable(self):
        code = "printf 'b\\na\\n' | sort | uniq -c\n"

        self.assertEqual(server.unavailable_shell_commands("bash", code), [])

    def test_uv_setup_block_is_reported(self):
        code = 'uv init tiffin-trail\ncd tiffin-trail\nuv add "fastapi[standard]"\n'

        self.assertEqual(server.unavailable_shell_commands("bash", code), ["uv"])

    def test_curl_is_reported_even_though_the_binary_exists(self):
        code = "curl -i http://127.0.0.1:8000/orders/9999\n"

        self.assertEqual(server.unavailable_shell_commands("sh", code), ["curl"])

    def test_python_blocks_are_not_screened_as_shell(self):
        self.assertEqual(server.unavailable_shell_commands("python", "import json\n"), [])

    def test_redirections_are_not_read_as_commands(self):
        code = "python3 report.py 2>&1 | tail -n 5\n"

        self.assertEqual(server.unavailable_shell_commands("bash", code), [])

    def test_separators_inside_a_quoted_argument_do_not_split_the_command(self):
        code = 'aws configservice put-config-rule --rule \'{"Name": "x", "Owner": "AWS"}\'\n'

        self.assertEqual(server.unavailable_shell_commands("bash", code), ["aws"])


class FragmentTests(unittest.TestCase):
    def test_a_decorator_without_its_app_is_reported(self):
        code = '@app.get("/orders/3312")\ndef get_order_3312():\n    return {"id": 3312}\n'

        self.assertEqual(server.undefined_top_level_names("python", code), ["app"])

    def test_a_complete_snippet_defines_what_it_uses(self):
        code = (
            "from fastapi import FastAPI\n"
            "app = FastAPI()\n"
            '@app.get("/health")\n'
            "def health():\n"
            "    return {}\n"
        )

        self.assertEqual(server.undefined_top_level_names("python", code), [])

    def test_a_loop_variable_counts_as_defined(self):
        code = "rows = [1, 2]\nfor row in rows:\n    print(row)\nrows.append(3)\n"

        self.assertEqual(server.undefined_top_level_names("python", code), [])


class WorkspaceGuardTests(unittest.TestCase):
    def test_workspace_creation_refuses_an_editor_that_cannot_import(self):
        payload = {
            "language": "python",
            "filename": "main_001.py",
            "code": "import httpx\nhttpx.get('http://127.0.0.1:8000/orders')\n",
        }

        with self.assertRaises(HTTPException) as caught:
            asyncio.run(server.create_onecompiler_workspace(payload))

        self.assertEqual(caught.exception.status_code, 400)
        self.assertIn("httpx", caught.exception.detail)

    def test_workspace_creation_refuses_an_incomplete_fragment(self):
        payload = {
            "language": "python",
            "filename": "main_001.py",
            "code": '@app.get("/orders/3312")\ndef get_order_3312():\n    return {}\n',
        }

        with self.assertRaises(HTTPException) as caught:
            asyncio.run(server.create_onecompiler_workspace(payload))

        self.assertEqual(caught.exception.status_code, 400)
        self.assertIn("app", caught.exception.detail)

    def test_workspace_creation_refuses_a_shell_block_the_sandbox_cannot_run(self):
        payload = {
            "language": "bash",
            "filename": "main_001.sh",
            "code": "uv init tiffin-trail\n",
        }

        with self.assertRaises(HTTPException) as caught:
            asyncio.run(server.create_onecompiler_workspace(payload))

        self.assertEqual(caught.exception.status_code, 400)
        self.assertIn("uv", caught.exception.detail)


if __name__ == "__main__":
    unittest.main()
