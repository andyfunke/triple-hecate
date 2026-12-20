"""Check the owner's sequence independently at each point of use."""
import csv
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills/triple-hecate"
ORDER = "decomposition enumeration recursion demarcation convergence".split()


class InvariantOrder(unittest.TestCase):
    def check_sequence(self, text):
        names = re.findall(r"\b(?:" + "|".join(ORDER) + r")\b", text.lower())
        self.assertEqual(names, ORDER)

    def test_readme(self):
        steps = (ROOT / "README.md").read_text().split("The five invariants are mandatory and ordered")[1].split("\n\n")[1]
        self.check_sequence(" ".join(re.findall(r"^\d+\. \*\*(\w+)\*\*", steps, re.M)))

    def test_specifications(self):
        for path in (ROOT / "triple_hecate.md", SKILL / "references/triple_hecate.md"):
            doc = path.read_text()
            with self.subTest(path=path):
                definitions = doc.split("#### E-T1")[1].split("The invariants run")[0]
                self.check_sequence(" ".join(re.findall(r"^- (\w+):", definitions, re.M)))
                steps = doc.split("The invariants run")[1].split("The output is")[0]
                self.check_sequence(" ".join(re.findall(r"^\d+\. (\w+)", steps, re.M)))
                self.check_sequence(doc.split("#### R-T2")[1].split("#### R-T3")[0])

    def test_skill(self):
        doc = (SKILL / "SKILL.md").read_text()
        self.check_sequence(" ".join(re.findall(r"^  \d+\. (\w+)", doc.split("**E-T1:")[1].split("**E-T2.")[0], re.M)))
        self.check_sequence(doc.split("**R-T2:")[1].split("**R-T3.")[0])

    def test_catalogue(self):
        with (SKILL / "assets/cell-catalogue.tsv").open() as f:
            pillars = [r["pillar"] for r in csv.DictReader(f, delimiter="\t")]
        self.assertEqual(pillars, [p for p in ORDER for _ in range(60)])
