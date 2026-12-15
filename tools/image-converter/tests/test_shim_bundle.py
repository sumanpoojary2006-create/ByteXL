"""index.html carries a copy of the shim; it must not drift from sandbox/."""

import importlib.util
import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).parents[1]
BUILD = ROOT / "build_shim_bundle.py"
SPEC = importlib.util.spec_from_file_location("build_shim_bundle", BUILD)
build = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = build
SPEC.loader.exec_module(build)


class ShimBundleTests(unittest.TestCase):
    def test_the_embedded_copy_matches_the_sandbox_sources(self):
        html = (ROOT / "index.html").read_text()

        self.assertEqual(
            build.current_bundle(html),
            build.bundle_text(),
            "index.html is out of date: run python build_shim_bundle.py",
        )

    def test_both_shims_are_present_and_parseable(self):
        html = (ROOT / "index.html").read_text()
        bundle = build.current_bundle(html)

        for name in ("pydantic.py", "fastapi.py"):
            with self.subTest(name=name):
                match = re.search(re.escape(json.dumps(name)) + r": (\".*?\"),\n", bundle, re.DOTALL)
                self.assertIsNotNone(match, f"{name} missing from the embedded bundle")
                source = json.loads(match.group(1))
                compile(source, name, "exec")



class NimbusFenceTests(unittest.TestCase):
    """The ```nimbus fence must produce a per-student workspace embed."""

    def setUp(self):
        self.html = (ROOT / "index.html").read_text()

    def test_the_fence_language_is_handled_before_language_screening(self):
        self.assertIn('if (rawLang === "nimbus")', self.html)

    def test_all_three_targets_are_supported(self):
        for attr in ("workspace", "fork", "template"):
            with self.subTest(attr=attr):
                self.assertIn(f"attrs.{attr}", self.html)

    def test_the_embed_points_at_the_platform(self):
        self.assertIn('const NIMBUS_BASE = "/nimbus"', self.html)

    def test_template_fence_embeds_nimbus_with_the_authenticating_same_origin_route(self):
        with tempfile.TemporaryDirectory() as directory:
            lesson = Path(directory) / "lesson.md"
            lesson.write_text('```nimbus template=python-fastapi name="Tiffin Trail" height=650\n```\n')
            subprocess.run(
                ["node", str(ROOT / "run_conversion.js"), directory, "http://127.0.0.1:9"],
                check=True,
                capture_output=True,
                text=True,
            )
            converted = lesson.read_text()

        self.assertIn(
            'src="/nimbus/template/python-fastapi?name=Tiffin%20Trail"',
            converted,
        )
        self.assertIn('<iframe', converted)
        self.assertIn('height="650"', converted)
        self.assertIn('title="Tiffin Trail Nimbus workspace"', converted)
        self.assertIn('allow="clipboard-read; clipboard-write; fullscreen"', converted)
        self.assertNotIn('target="_blank"', converted)

    def test_a_block_with_no_target_is_reported_rather_than_embedded(self):
        self.assertIn("nimbus-block-needs-template-workspace-or-fork", self.html)

if __name__ == "__main__":
    unittest.main()
