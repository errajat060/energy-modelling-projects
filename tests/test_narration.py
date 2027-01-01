import shutil
import subprocess
import unittest
from pathlib import Path


class NarrationTests(unittest.TestCase):
    @unittest.skipUnless(shutil.which("node"), "Node.js is required for JavaScript narration tests")
    def test_device_voices_and_playback(self):
        test = Path(__file__).with_name("test_narration.js")
        subprocess.run(["node", str(test)], check=True)
