"""Static fixture renderer contracts; human execution only."""

from contextlib import redirect_stdout
import io
from pathlib import Path
import tempfile
import unittest

from scripts import scenarios


class MultiTargetRendererTest(unittest.TestCase):
    def test_global_default_and_specific_override_use_distinct_fixtures(self):
        with tempfile.TemporaryDirectory() as temporary:
            output = Path(temporary)
            with redirect_stdout(io.StringIO()):
                scenarios.prepare_multi_target(output)
            config = (output / "multi-target-core.yml").read_text()
            present = str((scenarios.ROOT / "fixtures/present").resolve())
            missing = str((scenarios.ROOT / "fixtures/missing").resolve())
            self.assertIn('vars:\n  fixture_root: "' + present + '"', config)
            self.assertIn('  missing:\n    plugin: local/fixture-license', config)
            self.assertIn('    vars:\n      fixture_root: "' + missing + '"', config)
            self.assertEqual(config.count("plugin: local/fixture-license"), 2)
            with self.assertRaises(FileExistsError):
                scenarios.prepare_multi_target(output)


if __name__ == "__main__":
    unittest.main()
