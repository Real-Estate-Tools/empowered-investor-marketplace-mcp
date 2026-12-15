"""Unit tests for the repo scripts (standard library only).

    python3 -I -m unittest discover -s tests -t . -v      (from the repo root)
or  python3 -I tests/test_scripts.py
"""

from __future__ import annotations

import importlib.util
import unittest
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent.parent / "scripts"


def _load(name: str):
    spec = importlib.util.spec_from_file_location(name, SCRIPTS / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


lib = _load("eim_contract_lib")
check = _load("check_contract")


class FirstSentenceTest(unittest.TestCase):
    def test_plain_sentence(self):
        self.assertEqual(lib._first_sentence("Search listings. More detail."), "Search listings.")

    def test_does_not_split_on_eg(self):
        text = "List states (optionally matching locationQuery, e.g. a city). Then more."
        self.assertEqual(lib._first_sentence(text), "List states (optionally matching locationQuery, e.g. a city).")

    def test_does_not_split_on_ie_or_etc_or_vs(self):
        text = "Rents, i.e. monthly, vs. annual, etc. are shown. Next."
        self.assertEqual(lib._first_sentence(text), "Rents, i.e. monthly, vs. annual, etc. are shown.")

    def test_no_period_returns_text(self):
        self.assertEqual(lib._first_sentence("No period here"), "No period here")


class RepoUrlTest(unittest.TestCase):
    def test_canonical_url_passes(self):
        self.assertEqual(check.foreign_repo_urls(f"see {check.REPO_URL}/issues and {check.REPO_URL}.git"), [])

    def test_placeholder_url_fails(self):
        found = check.foreign_repo_urls("https://github.com/empowered-investor-marketplace/eim-mcp")
        self.assertEqual(len(found), 1)

    def test_shorthand_fails(self):
        self.assertEqual(len(check.foreign_repo_urls("claude plugin marketplace add some-org/eim-mcp")), 1)

    def test_unrelated_github_url_ignored(self):
        self.assertEqual(check.foreign_repo_urls("https://github.com/modelcontextprotocol/registry"), [])


if __name__ == "__main__":
    unittest.main()
