"""Checks the publishing rules without the internet or an API key: python -m unittest"""
import shutil, tempfile, unittest
from datetime import date
from pathlib import Path
import build, run

TODAY = date(2027, 1, 1)
URL = "https://www.uni.example/award"

def cand(**k):
    return run.Candidate(**({"title": "Test <b>Award</b>", "country": "Italy", "levels": ["master"], "summary": "Pays tuition.", "official_url": URL, "deadline": "2027-03-01"} | k))

def check(**k):
    return run.Check(**({"is_official_page": True, "is_open_now": True, "pakistanis_eligible": True, "fits_cs_it_students": True, "asks_for_suspicious_payment": False, "summary_is_accurate": True, "levels": ["master"], "deadline": "2027-03-01", "reason": "ok"} | k))

class Rules(unittest.TestCase):
    def p(self, c=None, k=None, hosts=("uni.example",), link=True):
        return run.problems(c or cand(), k or check(), set(hosts), TODAY, lambda u: link)

    def test_good(self):
        self.assertEqual(self.p(), [])

    def test_each_bad_answer_blocks(self):
        for k in ({"is_official_page": False}, {"is_open_now": False}, {"pakistanis_eligible": False}, {"fits_cs_it_students": False}, {"asks_for_suspicious_payment": True}, {"summary_is_accurate": False}, {"levels": []}, {"deadline": None}, {"deadline": "2027-04-01"}):
            self.assertTrue(self.p(k=check(**k)), k)

    def test_page_link_and_date(self):
        self.assertTrue(self.p(hosts=()))
        self.assertTrue(self.p(link=False))
        self.assertTrue(self.p(c=cand(official_url="javascript:alert(1)")))
        self.assertTrue(self.p(c=cand(deadline="2027-01-03"), k=check(deadline="2027-01-03")))

class Flow(unittest.TestCase):
    def setUp(self):
        self.d = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.d)
        (self.d / "site").mkdir()

    def go(self, cands, dry=False):
        return run.run(None, TODAY, dry, lambda *a: cands, lambda *a: (check(), {"uni.example"}), lambda u: True,
                       self.d / "data" / "p.json", self.d / "data" / "r.json", self.d / "site", self.d / "s.zip")

    def test_limit_expiry_duplicates_escape(self):
        run.save(self.d / "data" / "p.json", [cand(title="Old", official_url=URL + "/old", deadline="2026-12-31").model_dump() | {"added": "2026-12-01"}])
        pub, _ = self.go([cand(), cand(), cand(official_url=URL + "/2"), cand(official_url=URL + "/3")])
        self.assertEqual([x["official_url"] for x in pub], [URL, URL + "/2"])
        html = (self.d / "site" / "scholarships.html").read_text(encoding="utf-8")
        self.assertIn("Test &lt;b&gt;Award", html)
        self.assertNotIn("<b>Award", html)
        self.assertIn("1 March 2027", html)
        self.assertEqual(len(self.go([cand(official_url=URL + "/4")])[0]), 2)

    def test_dry_run_writes_nothing(self):
        self.go([cand()], dry=True)
        self.assertEqual(list((self.d / "site").iterdir()), [])
        self.assertFalse((self.d / "data").exists())

if __name__ == "__main__":
    unittest.main()
