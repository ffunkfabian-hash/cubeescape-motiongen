"""data/animationen.json (REF 0.45 "Cadence") is the index of the animation descriptions in docs/animationen.md: every entry has a
named anchor in the doc, phase tables, gaps and references that point to existing measurement rows. The doc and the index must not
drift apart: the anchors each section links to are exactly the entry's refs."""
import importlib.util
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = json.loads((ROOT / "data/animationen.json").read_text(encoding="utf-8"))
DOC = (ROOT / "docs/animationen.md").read_text(encoding="utf-8")
SPEC = importlib.util.spec_from_file_location("check_links", ROOT / "tools/check_links.py")
check_links = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(check_links)
GAMES = {"Destiny 2", "The Division 2"}


def sections() -> dict[str, str]:
    parts = re.split(r'\n<a id="(an-[^"]+)"></a>\n', DOC)
    return {parts[i]: re.split(r"\n## ", parts[i + 1])[0] for i in range(1, len(parts), 2)}


def linked_refs(body: str) -> set[str]:
    refs = set()
    for target in re.findall(r"\]\(([^)\s#]+)#([^)\s]+)\)", body):
        page, anchor = target
        refs.add(f"{page[3:] if page.startswith('../') else 'docs/' + page}#{anchor}")
    return refs


def plain(text: str) -> str:
    text = re.sub(r"\[([^\]]*)\]\(([^)\s]*)\)", lambda m: m.group(1), text)
    return text.replace("**", "").strip()


def doc_tables(body: str) -> list[list[list[str]]]:
    tables, current = [], None
    for line in body.split("\n"):
        if line.startswith("|"):
            if set(line.replace("|", "").strip()) <= set("- "):
                continue
            cells = [plain(c) for c in line.strip().strip("|").split(" | ")]
            current = [cells] if current is None else current + [cells]
        elif current is not None:
            tables.append(current)
            current = None
    if current:
        tables.append(current)
    return tables


class HeaderTests(unittest.TestCase):
    def test_header(self):
        self.assertEqual(next(iter(DATA)), "schema_version")
        self.assertEqual(DATA["schema_version"], 1)
        self.assertEqual(DATA["doc"], "docs/animationen.md")
        self.assertRegex(DATA["version"], r"^\d+\.\d+\.\d+$")
        self.assertGreaterEqual(tuple(int(x) for x in DATA["version"].split(".")), (0, 45, 0), "Index entstand in 0.45")
        self.assertIn("M", DATA["status"])
        self.assertIn("O", DATA["status"])


class EntryTests(unittest.TestCase):
    def test_both_games_and_unique_ids(self):
        ids = [a["id"] for a in DATA["animations"]]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertEqual({a["game"] for a in DATA["animations"]}, GAMES)
        self.assertGreaterEqual(len(ids), 20)

    def test_every_entry_has_tables_source_and_gaps(self):
        for entry in DATA["animations"]:
            with self.subTest(entry["id"]):
                self.assertTrue(entry["id"].startswith("an-"))
                self.assertIn(entry["kind"], {"sequence", "poses"})
                self.assertTrue(entry["source_line"])
                self.assertTrue(entry["gaps"], "jede Beschreibung nennt ihre Lücken")
                self.assertTrue(entry["tables"] and entry["tables"][0]["rows"])
                for table in entry["tables"]:
                    for row in table["rows"]:
                        self.assertEqual(list(row), table["columns"])

    def test_refs_point_to_existing_anchors(self):
        offered: dict[str, set[str]] = {}
        for entry in DATA["animations"]:
            self.assertTrue(entry["refs"], entry["id"])
            for ref in entry["refs"]:
                with self.subTest(entry=entry["id"], ref=ref):
                    page, anchor = ref.split("#", 1)
                    path = ROOT / page
                    self.assertTrue(path.exists())
                    if page not in offered:
                        offered[page] = check_links.anchors_of(path.read_text(encoding="utf-8"))
                    self.assertIn(anchor, offered[page])

    def test_not_describable_list(self):
        self.assertTrue(DATA["not_describable"])
        for row in DATA["not_describable"]:
            self.assertIn(row["game"], GAMES)
            self.assertTrue(row["animation"] and row["reason"])


class DriftTests(unittest.TestCase):
    def test_doc_sections_match_index(self):
        found = sections()
        self.assertEqual(list(found), [a["id"] for a in DATA["animations"]])
        for entry in DATA["animations"]:
            with self.subTest(entry["id"]):
                self.assertEqual(linked_refs(found[entry["id"]]), set(entry["refs"]))
                self.assertIn(f"### {entry['code']} · {entry['game']} · {entry['title']}", found[entry["id"]])

    def test_tables_and_gaps_match_the_doc(self):
        found = sections()
        for entry in DATA["animations"]:
            with self.subTest(entry["id"]):
                tables = doc_tables(found[entry["id"]])
                self.assertEqual(len(tables), len(entry["tables"]))
                for doc_table, table in zip(tables, entry["tables"]):
                    self.assertEqual(doc_table[0], table["columns"])
                    self.assertEqual(doc_table[1:], [list(row.values()) for row in table["rows"]])
                gaps = re.search(r"\*\*Lücken:\*\*(.*?)(?=\n- |\n\n|\Z)", found[entry["id"]], flags=re.S)
                self.assertIsNotNone(gaps)
                self.assertEqual(plain(" ".join(part.strip() for part in gaps.group(1).split("\n"))), entry["gaps"])


if __name__ == "__main__":
    unittest.main()
