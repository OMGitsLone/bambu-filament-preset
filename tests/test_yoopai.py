"""Smoke-test the YOOPAI catalog and generated profiles with synthetic Studio fixtures."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "add_filament.py"


class YoopaiTest(unittest.TestCase):
    def run_cli(self, *args):
        return subprocess.check_output([sys.executable, str(SCRIPT), *args], text=True)

    def test_catalog(self):
        self.assertIn("YOOPAI", self.run_cli("--list-brands"))
        materials = self.run_cli("--list-materials", "Yoopai 3D")
        self.assertIn("Matte PLA+", materials)
        self.assertIn("220 (190-230)", materials)
        self.assertIn("PLA+ 2.0", self.run_cli("--list-materials", "SUNLU"))

    def test_dry_run(self):
        models = ["A1", "A1 mini", "P2S", "X2D"]
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            parents = root / "system" / "BBL" / "filament"
            parents.mkdir(parents=True)
            (root / "BambuStudio.conf").write_text(json.dumps({
                "app": {"preset_folder": "test", "version": "02.09.02.65"}
            }))
            for model in models:
                machine = f"Bambu Lab {model} 0.4 nozzle"
                parent = f"Generic PLA @BBL {model} 0.4 nozzle"
                (parents / f"{parent}.json").write_text(json.dumps({
                    "name": parent, "setting_id": "fixture", "compatible_printers": [machine]
                }))
                for material, nozzle, mvs in [
                    ("PLA+ Matte", "215", "14"), ("INGEO PLA+", "220", "16")
                ]:
                    with self.subTest(model=model, material=material):
                        output = self.run_cli("--bambu-dir", tmp, "--machine", machine,
                                              "--vendor", "Yoo Pai", "--material", material,
                                              "--color", "Navy Blue", "--dry-run")
                        profile, _ = json.JSONDecoder().raw_decode(output[output.index("{"):])
                        self.assertEqual(profile["compatible_printers"], [machine])
                        self.assertEqual(profile["inherits"], parent)
                        self.assertEqual(profile["filament_vendor"], ["YOOPAI"])
                        self.assertEqual(profile["nozzle_temperature"], [nozzle])
                        self.assertEqual(profile["filament_max_volumetric_speed"], [mvs])
                        self.assertEqual(profile["textured_plate_temp"], ["55"])
                        self.assertIn("base_id = fixture", output)
            self.assertFalse((root / "user").exists())


if __name__ == "__main__":
    unittest.main()
