import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tracker"))
import tempfile
import check, common, new_site, panels, record, report
CFG = {"questions": [{"id": "b1", "type": "brand", "text": "x"}]}
GOOD = '<html><head><title>T</title><meta name="description" content="d"><link rel="canonical" href="https://a.test/p"><script type="application/ld+json">{"a":1}</script></head><body><h1>Hi</h1><p>' + "word " * 90 + "</p></body></html>"
class T(unittest.TestCase):
    def test_good_page(self): self.assertTrue(all(check.check_page("https://a.test", "/p", (200, GOOD, 5, ""))["checks"].values()))
    def test_header_and_robots_rules(self):
        c = check.check_page("https://a.test", "/p", (200, GOOD, 5, "noindex"), ["Googlebot"])["checks"]
        self.assertFalse(c["allowed in search"]); self.assertFalse(c["robots rules let them in"])
    def test_hidden_and_thin_page(self):
        c = check.check_page("https://a.test", "/p", (200, '<meta name="robots" content="noindex"><script>' + "w " * 200 + "</script>", 5, ""))["checks"]
        self.assertFalse(c["allowed in search"]); self.assertFalse(c["text without JavaScript"])
    def test_no_answer(self): self.assertFalse(any(check.check_page("https://a.test", "/p", (0, "", None, ""))["checks"].values()))
    def test_bot_only_page_is_caught(self):
        def fetch(u, agent="b"): return (200, GOOD + ("secret" if agent != "b" else ""), 1, "")
        old = check.load_site; check.load_site = lambda s: {"url": "https://a.test", "pages": ["/"], "crawlers": {"GPT": "x"}}
        try: self.assertFalse(check.run("x", fetch)["crawlers"]["GPT"]["same_as_people"])
        finally: check.load_site = old
    def bad(self, kind, row):
        with self.assertRaises((SystemExit, ValueError)): record.validate(kind, {"date": "2026-12-11", "source": "s", **row}, CFG)
    def test_bad_rows(self):
        self.bad("search", {"engine": "google", "clicks": 1})
        self.bad("search", {"engine": "google", "clicks": 5, "impressions": 2, "start": "2026-12-01", "end": "2026-12-02"})
        self.bad("ai", {"question": "zz", "surface": "g", "status": "completed"})
        self.bad("ai", {"question": "b1", "surface": "g", "status": "completed", "known": 1, "recommended": False, "linked": False})
        self.bad("outcome", {"start": "2026-12-01", "end": "2026-12-02", "inquiries": 1, "email": "x"})
        self.bad("outcome", {"start": "2026-12-01", "end": "2026-12-02", "inquiries": -1})
    def test_unknown_is_not_zero(self): self.assertEqual((report.state(None), report.state(0), report.state(2, 8), report.state(8, 8)), ("unknown", "none", "part", "done"))
    def test_correction_wins(self): self.assertEqual(report.latest_by_key([{"key": "a", "v": 1}, {"key": "a", "v": 2}])[0]["v"], 2)
    def test_chart(self):
        self.assertIn("First reading", report.chart([("2026-12-11", 0)], "x", "%")); self.assertIn("up 5", report.chart([("2026-12-11", 0), ("2026-12-12", 5)], "x", "%"))
    def test_site_name_guard(self):
        with self.assertRaises(SystemExit): common.site_dir("../x")
    def ai(self, q, **k): return {"question": q, "surface": "G", "date": "2026-12-11", "status": "completed", "known": False, "recommended": False, "linked": False, **k}
    def test_index_math(self):
        t = {"b1": "brand", "n1": "buyer", "n2": "buyer"}
        m = panels.measure(t, [self.ai("b1", known=True, tone="positive"), self.ai("n1", recommended=True, position=2, linked=True, others=["X", "Y", "Z"]), self.ai("n2", others=["x"])])
        self.assertEqual(m["axes"], {"Mentions": 50, "Ranking": 38, "Citations": 33, "Sentiment": 100}); self.assertEqual((m["index"], m["rank"], m["brands"][0]), (55, 2, ("X", 2)))
        self.assertIsNone(panels.measure(t, [self.ai("n1")])["index"])
        self.assertEqual(panels.measure(t, [self.ai("b1"), self.ai("n1"), self.ai("n2")])["axes"]["Sentiment"], None)
    def test_missing_numbers_are_not_zero(self):
        t = {"b1": "brand", "n1": "buyer"}
        m = panels.measure(t, [self.ai("b1", known=True), self.ai("n1", recommended=True)])  # old row without a position
        self.assertIsNone(m["axes"]["Ranking"]); self.assertIsNone(m["index"])
        self.assertIsNone(panels.measure(t, [self.ai("n1")])["index"])  # brand question has no answer
        cfg = {"name": "X", "questions": [dict(id="b1", type="brand", text="b"), dict(id="n1", type="buyer", text="n")]}
        page = panels.panel(cfg, [self.ai(q, status="failed") for q in t], "G", "2026-12-11", False, report.chart)
        self.assertEqual(page.count("<strong>N/A</strong>"), 4)
    def test_new_website_gets_the_same_dashboard(self):
        old = common.ROOT
        with tempfile.TemporaryDirectory() as d:
            common.ROOT = Path(d)
            try:
                new_site.make("shop", "A <b>Shop</b>", "https://shop.test", "phone cases", "Manila")
                page = report.render("shop"); self.assertIn("Not measured yet", page); self.assertNotIn("<b>Shop</b>", page)
                for q in ("b1", "b2", "n1", "n2", "n3", "n4", "n5"): common.append("shop", "ai", {**self.ai(q), "surface": "ChatGPT", "key": q, "saved": "x", "note": "<script>x</script>"})
                page = report.render("shop")
                for part in ("AI Visibility Index", "Mentions progress", "Who AI names", "Citations (", "How people find us", 'id="clock"', "At a glance"): self.assertIn(part, page)
                self.assertNotIn("<script>x", page)
                look = Path(d) / "sites/shop/theme"; look.mkdir(); (look / "a.woff2").write_bytes(b"x"); (look / "logo-dark.png").write_bytes(b"x"); (look / "theme.css").write_text("b{src:url(a.woff2)}")
                page = report.render("shop"); self.assertIn("b{src:url(data:font/woff2;base64,eA==)}", page); self.assertIn('alt="A &lt;b&gt;Shop', page)
                with self.assertRaises(SystemExit): new_site.make("shop", "x", "https://x.test", "y")
            finally: common.ROOT = old
if __name__ == "__main__": unittest.main()
