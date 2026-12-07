import json
import pathlib
import unittest

class DashboardContract(unittest.TestCase):
    def setUp(self):
        self.dashboard = json.loads(pathlib.Path(__file__).with_name("dashboard.json").read_text())

    def test_panels_and_datasources(self):
        panels = self.dashboard["panels"]
        self.assertEqual(len(panels), 4)
        self.assertEqual(len({p["id"] for p in panels}), 4)
        self.assertEqual(self.dashboard["templating"]["list"][0]["name"], "datasource")
        for panel in panels:
            self.assertEqual(panel["datasource"]["uid"], "${datasource}")
            self.assertEqual(panel["targets"][0]["datasource"], panel["datasource"])
            self.assertIn("service", panel["targets"][0]["expr"])
            pos = panel["gridPos"]
            self.assertLessEqual(pos["x"] + pos["w"], 24)

    def test_units_and_queries(self):
        panels = self.dashboard["panels"]
        self.assertEqual([p["fieldConfig"]["defaults"]["unit"] for p in panels],
                         ["ops", "percentunit", "s", "short"])
        self.assertIn("histogram_quantile(0.95", panels[2]["targets"][0]["expr"])
        self.assertIn(" > 0)", panels[1]["targets"][0]["expr"])
        self.assertIn('outcome="error"', panels[1]["targets"][0]["expr"])

if __name__ == "__main__":
    unittest.main()
