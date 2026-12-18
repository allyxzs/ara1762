import json
import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "src"))
from muay_thai_camp.core import DEMO_INPUT, InputError, analyze, chart_svg, validate, week_factor
from muay_thai_camp.server import handle
from muay_thai_camp.web import PAGE


class CoreTests(unittest.TestCase):
    def test_demo_weekly_minutes(self):
        d = analyze(DEMO_INPUT)
        self.assertEqual(d["hero"]["values"], [450, 486, 522, 391, 594, 505])

    def test_demo_totals(self):
        d = analyze(DEMO_INPUT)
        self.assertEqual(d["totals"]["peak"], 594)
        self.assertEqual(d["totals"]["restDays"], 2)
        self.assertEqual(d["totals"]["padMin"], 31)
        self.assertEqual(d["totals"]["clinchMin"], 22)

    def test_deload_and_taper_phases(self):
        self.assertEqual(week_factor(4, 6)[1], "phase_deload")
        self.assertEqual(week_factor(6, 6)[1], "phase_taper")
        self.assertEqual(week_factor(1, 6)[1], "phase_build")

    def test_clinch_focus_shifts_minutes(self):
        balanced = analyze(DEMO_INPUT)["totals"]
        clinch = analyze({**DEMO_INPUT, "focus": "clinch"})["totals"]
        self.assertGreater(clinch["clinchMin"], balanced["clinchMin"])
        self.assertLess(clinch["padMin"], balanced["padMin"])

    def test_no_rest_day_warns(self):
        d = analyze({**DEMO_INPUT, "sessionsPerWeek": 7})
        self.assertEqual(d["rows"][-1]["v"], "@rec_ease")

    def test_invalid_inputs(self):
        for bad in ({**DEMO_INPUT, "weeks": 0}, {**DEMO_INPUT, "level": "pro"},
                    {**DEMO_INPUT, "focus": "sparring"}, None):
            with self.assertRaises(InputError):
                validate(bad)

    def test_chart_is_deterministic_svg(self):
        self.assertEqual(chart_svg(), chart_svg())
        self.assertIn("<svg", chart_svg())


class WebTests(unittest.TestCase):
    def test_health(self):
        status, _, body = handle("GET", "/api/health")
        self.assertEqual(status, 200)
        self.assertEqual(json.loads(body), {"ok": True, "agente": "ara1762", "porta": 17620})

    def test_demo_and_plan_endpoints(self):
        self.assertEqual(handle("GET", "/api/demo")[0], 200)
        status, _, body = handle("POST", "/api/plan", json.dumps(DEMO_INPUT).encode())
        self.assertEqual(status, 200)
        self.assertEqual(json.loads(body)["totals"]["peak"], 594)
        self.assertEqual(handle("POST", "/api/plan", b"{bad")[0], 400)
        self.assertEqual(handle("GET", "/nope")[0], 404)

    def test_trilingual_dictionaries(self):
        start = PAGE.index("var I18N = ") + len("var I18N = ")
        end = PAGE.index(";\nvar FIELDS")
        dicts = json.loads(PAGE[start:end])
        self.assertEqual(sorted(dicts["pt"]), sorted(dicts["en"]))
        self.assertEqual(sorted(dicts["es"]), sorted(dicts["en"]))
        self.assertIn('localStorage.getItem("ara1762-lang") || "en"', PAGE)
        self.assertIn('data-lang="pt"', PAGE)

    def test_readmes_exist_and_link(self):
        root = pathlib.Path(__file__).resolve().parent.parent
        for name in ("README.md", "README.pt-BR.md", "README.es.md"):
            self.assertTrue((root / name).exists(), name)
        en = (root / "README.md").read_text(encoding="utf-8")
        self.assertIn("README.pt-BR.md", en)
        self.assertIn("assets/demo.gif", en)


if __name__ == "__main__":
    unittest.main()
