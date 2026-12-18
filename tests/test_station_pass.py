import json
import os
import re
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from station_pass.core import (plan, orbital_period_min, orbital_speed_km_s,
                               horizon_central_angle_deg, max_pass_duration_min,
                               DEMO_INPUT)
from station_pass.grafico import grafico_svg
from station_pass.web import PAGE

ROOT = os.path.join(os.path.dirname(__file__), "..")


class CoreTest(unittest.TestCase):
    def test_iss_like_period(self):
        # ISS at ~420 km: period about 92.8 min, speed about 7.66 km/s.
        self.assertAlmostEqual(orbital_period_min(420), 92.8, delta=0.6)
        self.assertAlmostEqual(orbital_speed_km_s(420), 7.66, delta=0.05)

    def test_horizon_and_duration(self):
        self.assertAlmostEqual(horizon_central_angle_deg(420), 20.3, delta=0.6)
        self.assertTrue(8 < max_pass_duration_min(420) < 12)

    def test_demo_plan(self):
        result = plan(DEMO_INPUT)
        self.assertTrue(result["reachable"])
        self.assertGreater(len(result["passes"]), 0)
        self.assertEqual(len(result["steps"]), 6)
        for p in result["passes"]:
            self.assertLess(p["aosUtc"], p["tcaUtc"])
            self.assertLess(p["tcaUtc"], p["losUtc"])
            self.assertTrue(0 < p["maxElevationDeg"] <= 90)

    def test_deterministic(self):
        self.assertEqual(plan(DEMO_INPUT), plan(DEMO_INPUT))

    def test_unreachable_latitude(self):
        inp = dict(DEMO_INPUT, inclinationDeg=10, observerLat=70)
        result = plan(inp)
        self.assertFalse(result["reachable"])
        self.assertEqual(result["passes"], [])

    def test_validation(self):
        with self.assertRaises(ValueError):
            plan(dict(DEMO_INPUT, altitudeKm=50))
        with self.assertRaises(ValueError):
            plan(dict(DEMO_INPUT, days=99))

    def test_grafico_deterministic(self):
        svg = grafico_svg()
        self.assertEqual(svg, grafico_svg())
        self.assertIn("Pass arc", svg)


class I18nTest(unittest.TestCase):
    def keys(self, lang):
        m = re.search(r'"%s":\s*\{([^}]*)\}' % lang, PAGE)
        self.assertIsNotNone(m, lang)
        return set(re.findall(r'"([A-Za-z_]+)":', m.group(1)))

    def test_trilingual_dictionaries(self):
        en, pt, es = self.keys("en"), self.keys("pt"), self.keys("es")
        self.assertGreaterEqual(len(en), 15)
        self.assertEqual(en, pt)
        self.assertEqual(en, es)

    def test_selector_and_preference(self):
        for want in ('data-lang="en"', 'data-lang="pt"', 'data-lang="es"', "localStorage"):
            self.assertIn(want, PAGE)

    def test_readmes_link(self):
        with open(os.path.join(ROOT, "README.md"), encoding="utf-8") as fh:
            en = fh.read()
        for link in ("README.pt-BR.md", "README.es.md", "assets/demo.gif"):
            self.assertIn(link, en)
        for name in ("README.pt-BR.md", "README.es.md"):
            self.assertTrue(os.path.exists(os.path.join(ROOT, name)))


class ServerTest(unittest.TestCase):
    def test_health_payload_shape(self):
        from station_pass.server import PORTA
        self.assertEqual(PORTA, 14100)
        payload = json.dumps({"ok": True, "agente": "ara1410", "porta": PORTA})
        self.assertIn('"ara1410"', payload)


if __name__ == "__main__":
    unittest.main()
