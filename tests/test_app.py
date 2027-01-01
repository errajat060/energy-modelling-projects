"""The iOS app: the copy of the website must be complete, and nothing private may be in it."""
import json, plistlib, re, shutil, subprocess, unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


@unittest.skipUnless(shutil.which("node"), "Node.js is not installed")
class App(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        run = subprocess.run(["node", "scripts/build_app.mjs"], cwd=ROOT, capture_output=True, text=True)
        assert run.returncode == 0, run.stderr
        cls.pages = {p.relative_to(ROOT / "public").as_posix(): p.read_text() for p in (ROOT / "public").rglob("*.html")}

    def test_every_page_is_in_the_app(self):
        site = {p.relative_to(ROOT / "docs").as_posix() for p in (ROOT / "docs").rglob("*.html")}
        self.assertEqual(set(self.pages), site | {"offline.html"})

    def test_pages_work_without_a_web_server(self):
        for name, text in self.pages.items():
            if name == "offline.html":
                continue
            text = re.sub(r"<script\b.*?</script>", "", text, flags=re.S)
            self.assertIn("viewport-fit=cover", text, name)
            for link in re.findall(r'<a\b[^>]*?\shref="([^"]*)"', text):
                if not re.match(r"[a-z][a-z0-9+.-]*:|//|#|\?", link, re.I):
                    self.assertNotRegex(link.split("#")[0].split("?")[0], r"/$|^$|\.\.$", f"{name}: {link}")

    def test_no_pdf_and_no_tracking(self):
        self.assertEqual([p for p in (ROOT / "public").rglob("*") if p.suffix == ".pdf" or p.name.startswith(".env")], [])
        for name, text in self.pages.items():
            self.assertNotRegex(text, r"goatcounter|gc\.zgo\.at|navigator\.serviceWorker\.register", name)

    def test_settings(self):
        config = json.loads((ROOT / "capacitor.config.json").read_text())
        self.assertEqual((config["appId"], config["webDir"]), ("io.github.errajat060.h2hub", "public"))
        self.assertNotIn("url", config["server"])
        info = plistlib.loads((ROOT / "ios/App/App/Info.plist").read_bytes())
        self.assertTrue(info["NSMicrophoneUsageDescription"] and info["NSSpeechRecognitionUsageDescription"])


if __name__ == "__main__":
    unittest.main()
