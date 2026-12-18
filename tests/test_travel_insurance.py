import os, re, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from travel_insurance.core import analyze, demo, flags, grafico_svg, score
from travel_insurance.web import PAGE
ROOT = os.path.join(os.path.dirname(__file__), "..")
class Core(unittest.TestCase):
    def test_demo_ranking(self):
        r = demo(); self.assertEqual(r["summary"]["count"], 5)
        self.assertEqual(r["cards"][0]["name"], "Aurora Shield Plus")
        self.assertEqual(r["summary"]["best"], "Aurora Shield Plus")
    def test_score_bounds(self):
        p = {"name":"X","premium":100,"medical":999999,"baggage":9999,"cancellation":99999,"deductible":0,"assistance":True}
        self.assertEqual(score(p), 100.0)
        p.update(medical=0, baggage=0, cancellation=0, deductible=500, assistance=False)
        self.assertEqual(score(p), 0.0)
    def test_flags(self):
        p = {"name":"X","premium":10,"medical":1000,"baggage":10,"cancellation":0,"deductible":900,"assistance":False}
        self.assertEqual(flags(p), ["low_medical","no_assistance","high_deductible","thin_baggage"])
    def test_best_respects_minimum(self):
        ps = [{"name":"CheapThin","premium":10,"medical":1000,"baggage":3000,"cancellation":10000,"deductible":0,"assistance":True},
              {"name":"Solid","premium":200,"medical":200000,"baggage":1000,"cancellation":1000,"deductible":100,"assistance":True}]
        self.assertEqual(analyze(ps)["summary"]["best"], "Solid")
    def test_grafico_deterministic(self):
        self.assertEqual(grafico_svg(), grafico_svg()); self.assertIn("Aurora Shield Plus", grafico_svg())
class I18n(unittest.TestCase):
    def keys(self, lang):
        block = re.search(lang + r":\{([^}]*)\}", PAGE).group(1)
        return set(re.findall(r"'([A-Za-z_]+)':", block))
    def test_key_parity(self):
        self.assertEqual(self.keys("en"), self.keys("pt")); self.assertEqual(self.keys("en"), self.keys("es"))
        self.assertGreater(len(self.keys("en")), 20)
    def test_selector_and_storage(self):
        for s in ['data-lang="en"','data-lang="pt"','data-lang="es"',"localStorage","ara1818-lang","||'en'"]:
            self.assertIn(s, PAGE)
    def test_readmes_link(self):
        for f in ["README.md","README.pt-BR.md","README.es.md"]:
            txt = open(os.path.join(ROOT,f),encoding="utf-8").read()
            for link in ["README.md","README.pt-BR.md","README.es.md"]: self.assertIn(link, txt)
if __name__ == "__main__": unittest.main()
