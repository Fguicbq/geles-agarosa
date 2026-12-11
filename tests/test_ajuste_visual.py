import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from PIL import Image, ImageChops


SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "rotular.py"


class AjusteVisualTest(unittest.TestCase):
    def ejecutar(self, ruta, nombre):
        destino = ruta.parent / nombre
        result = subprocess.run(
            [sys.executable, str(SCRIPT), "rotular", str(ruta), str(destino)],
            capture_output=True, text=True, check=True,
        )
        return destino

    def test_genera_comparacion_solo_con_mejora(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            img = Image.new("RGB", (400, 180), (12, 12, 12))
            img.paste((24, 24, 24), (130, 50, 180, 62))
            img.paste((255, 255, 255), (210, 70, 260, 77))
            img.save(root / "original.png")
            data = {
                "imagen": "original.png",
                "recorte": {"centro": [200, 90], "tamano": [400, 180]},
                "carriles": [{"x": 70, "marcador": "1 kb"}, {"x": 155}, {"x": 235}],
            }
            path = root / "config.json"
            path.write_text(json.dumps(data), encoding="utf-8")
            baseline = self.ejecutar(path, "solo-rotulos")
            self.assertFalse((baseline / "comparacion.png").exists())
            data["ajuste_visual"] = {
                "modo": "auto",
                "zonas": [{"banda": [130, 50, 180, 62], "fondo": [130, 65, 180, 77]}],
            }
            path.write_text(json.dumps(data), encoding="utf-8")
            visual = self.ejecutar(path, "ajuste")
            audit = json.loads((visual / "ajuste-visual.json").read_text(encoding="utf-8"))
            self.assertEqual(audit["estado"], "aplicado")
            with Image.open(visual / "recorte.png") as raw, Image.open(baseline / "recorte.png") as old:
                self.assertIsNone(ImageChops.difference(raw, old).getbbox())
            with Image.open(visual / "comparacion.png") as pair, \
                    Image.open(baseline / "gel-rotulado.png") as raw_panel:
                self.assertEqual(pair.width, raw_panel.width)
                self.assertIsNone(ImageChops.difference(pair.crop((0, 0, raw_panel.width, raw_panel.height)), raw_panel).getbbox())
            with Image.open(visual / "recorte-editado.png") as edited:
                self.assertGreater(edited.getpixel((135, 55))[0]-edited.getpixel((135, 69))[0], 12)
                self.assertLess(edited.getpixel((220, 73))[0], 255)
                self.assertEqual(edited.getpixel((100, 90)), edited.getpixel((300, 90)))

            data["ajuste_visual"]["zonas"][0]["banda"] = [130, 80, 180, 92]
            path.write_text(json.dumps(data), encoding="utf-8")
            fallback = self.ejecutar(path, "sin-mejora")
            self.assertFalse((fallback / "comparacion.png").exists())
            self.assertEqual(json.loads((fallback / "ajuste-visual.json").read_text())["estado"], "sin_mejora")


if __name__ == "__main__":
    unittest.main()
