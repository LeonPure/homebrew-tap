from __future__ import annotations

import unittest

from scripts.render_formula import parse_checksums, render_formula


class RenderFormulaTests(unittest.TestCase):
    def setUp(self) -> None:
        self.checksums = {
            "portboard-darwin-arm64.tar.gz": "a" * 64,
            "portboard-darwin-x64.tar.gz": "b" * 64,
            "portboard-linux-arm64.tar.gz": "c" * 64,
            "portboard-linux-x64.tar.gz": "d" * 64,
        }

    def test_renders_all_release_archives(self) -> None:
        formula = render_formula("v1.2.3rc1", self.checksums)

        self.assertIn('version "1.2.3rc1"', formula)
        for target, checksum in (
            ("darwin-arm64", "a" * 64),
            ("darwin-x64", "b" * 64),
            ("linux-arm64", "c" * 64),
            ("linux-x64", "d" * 64),
        ):
            self.assertIn(f"portboard-{target}.tar.gz", formula)
            self.assertIn(checksum, formula)

    def test_rejects_invalid_tag(self) -> None:
        with self.assertRaisesRegex(ValueError, "invalid PortBoard release tag"):
            render_formula("latest", self.checksums)

    def test_requires_every_platform_checksum(self) -> None:
        del self.checksums["portboard-linux-x64.tar.gz"]

        with self.assertRaisesRegex(ValueError, "missing checksum"):
            render_formula("v1.2.3", self.checksums)

    def test_parses_binary_and_text_checksum_markers(self) -> None:
        checksums = parse_checksums(f"{'a' * 64}  one.tar.gz\n{'b' * 64} *two.tar.gz\n")

        self.assertEqual(checksums, {"one.tar.gz": "a" * 64, "two.tar.gz": "b" * 64})


if __name__ == "__main__":
    unittest.main()
