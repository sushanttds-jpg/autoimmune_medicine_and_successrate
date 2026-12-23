import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import autoimmune_medicines_success_rate as m


class TestLoadMedicines(unittest.TestCase):
    def test_twenty_medicines_with_the_expected_fields(self):
        meds = m.load_medicines()
        self.assertEqual(len(meds), 20)
        self.assertTrue(all(set(x) == {"name", "success_rate", "category"} for x in meds))

    def test_values_are_sensible(self):
        meds = m.load_medicines()
        self.assertTrue(all(isinstance(x["success_rate"], int) and 0 < x["success_rate"] <= 100 for x in meds))
        self.assertEqual(len({x["name"] for x in meds}), 20)  # no duplicates

    def test_six_drug_classes(self):
        self.assertEqual(len({x["category"] for x in m.load_medicines()}), 6)

    def test_reads_a_custom_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "x.csv"
            path.write_text("name,success_rate,category\nDrugA,70,Class1\n")
            self.assertEqual(m.load_medicines(path), [{"name": "DrugA", "success_rate": 70, "category": "Class1"}])


class TestClassColor(unittest.TestCase):
    def test_every_class_in_the_data_has_its_own_colour(self):
        classes = {x["category"] for x in m.load_medicines()}
        self.assertEqual(len({m.class_color(c) for c in classes}), len(classes))

    def test_a_new_class_gets_the_spare_colour(self):
        self.assertEqual(m.class_color("Gold salts"), m.OTHER_COLOR)


class TestCategorySummary(unittest.TestCase):
    def test_counts_and_stats(self):
        meds = [{"name": "a", "success_rate": 60, "category": "X"},
                {"name": "b", "success_rate": 80, "category": "X"},
                {"name": "c", "success_rate": 90, "category": "Y"}]
        out = m.category_summary(meds)
        self.assertEqual(out["X"], {"count": 2, "min": 60, "mean": 70.0, "max": 80})
        self.assertEqual(out["Y"]["count"], 1)

    def test_matches_the_chart_averages(self):
        out = m.category_summary(m.load_medicines())
        self.assertEqual(round(out["Biologics"]["mean"], 1), 80.7)   # the figure shown on the chart
        self.assertEqual(out["JAK Inhibitors"]["mean"], 84.0)
        self.assertEqual(sum(v["count"] for v in out.values()), 20)


if __name__ == "__main__":
    unittest.main()
