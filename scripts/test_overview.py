"""Exercise public data and the checker as used by a standalone clone."""
import json
from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]


def read(name):
    return json.loads((ROOT / name).read_text(encoding="utf-8"))


class CatalogTest(unittest.TestCase):
    def test_top_grades(self):
        schema = read("schemas/rarity.enum.json")
        grades = dict(zip(schema["x-enumNames"], schema["enum"], strict=True))
        self.assertEqual(grades["Archived"], "Archived(XU)")
        self.assertEqual(grades["LegendaryNerd"], "LegendaryNerd(LU)")

    def test_number_families_and_original_spelling(self):
        rows = {r["PartNumber"]: r for r in read("overview/tesla_mh_series_ic_overview.json")}
        for part, key in [("MH74S03S", "74x03"), ("MH7403S", "74x03"),
                          ("MH5490AS", "74x90"), ("MHF4030B", "4030"),
                          ("MHB4032", "MHB4032"), ("MHB2102A/4", "MHB2102A/4")]:
            self.assertEqual(rows[part]["LogicNumber"], key)
        self.assertEqual(rows["MH102"]["CompatiblePartNumbers"], [])
        self.assertIn("8214", rows["MH3214"]["CompatiblePartNumbers"])
        self.assertIn("74x416", rows["MH3216"]["CompatiblePartNumbers"])
        self.assertEqual(rows["MH74ALS257"]["Verification"], "planned")
        self.assertNotIn("74x150", rows["MH74150"]["CompatiblePartNumbers"])

    def test_bad_evidence_rejected(self):
        from check_overview import MASTER, validate, unique
        rows = read(MASTER)
        books = read("datasheets/catalogs.json")
        evidence = unique(read("docs/rarity-evidence.json"))
        for field, bad in [("Rarity", ""), ("Package", "DIL-16"), ("DisplayedQuantity", "0")]:
            proof = dict(evidence)
            proof["MH74ALS00"] = {**proof["MH74ALS00"], field: bad}
            with self.subTest(field=field), self.assertRaisesRegex(ValueError, "MH74ALS00"):
                validate(rows, books, proof, {})

    def test_catalog_backed_offer_requires_matching_part_and_stock(self):
        from check_overview import MASTER, validate, unique
        rows = read(MASTER)
        books = read("datasheets/catalogs.json")
        evidence = unique(read("docs/rarity-evidence.json"))
        part = "MH5400S"
        for field, bad in [("DisplayedQuantity", "0"),
                           ("Package", "DIL-16"), ("PackageSource", "unverified"),
                           ("Source", "https://www.soucastka.cz/mh5404s")]:
            with self.subTest(field=field), self.assertRaisesRegex(ValueError, part):
                proof = {**evidence[part], field: bad}
                validate(rows, books, {**evidence, part: proof}, {})

    def test_shop_prices_are_not_published(self):
        from check_overview import MASTER, validate, unique
        rows = read(MASTER)
        books = read("datasheets/catalogs.json")
        evidence = unique(read("docs/rarity-evidence.json"))
        validate(rows, books, evidence, {})
        part = "MH5400S"
        for field, bad in [("UnitPrice", "35 Kč"), ("Reason", "単品1個・35 Kč。"),
                           ("Reason", "小売単価 41 ₽・19個の表示。")]:
            with self.subTest(field=field, bad=bad), self.assertRaisesRegex(ValueError, part):
                validate(rows, books, {**evidence, part: {**evidence[part], field: bad}}, {})

    def test_new_offers_and_unavailable_parts(self):
        from check_overview import MASTER, validate, unique
        rows = read(MASTER)
        books = read("datasheets/catalogs.json")
        evidence = unique(read("docs/rarity-evidence.json"))
        validate(rows, books, evidence, {})
        for part, field, bad in [
            ("MH74ALS20", "Source", "https://www.kondik.cz/io-mh74als200/"),
            ("MH54ALS30", "Source", evidence["MH54ALS20"]["Source"]),
            ("MH8404", "DisplayedQuantity", "0"),
            ("MHB1012C", "EvidenceType", "sold-out"),
            ("MHB5514", "AdditionalSource", ""),
            ("MHB5514", "DisplayedQuantity", "1"),
            ("MHB5514", "PackageSource", "unverified"),
        ]:
            with self.subTest(part=part, field=field), self.assertRaisesRegex(ValueError, part):
                proof = {**evidence[part], field: bad}
                validate(rows, books, {**evidence, part: proof}, {})

    def test_published_derived_files_match_master(self):
        subprocess.run([sys.executable, "scripts/check_overview.py"], cwd=ROOT, check=True)
        refs = read("overview/compatible_part_numbers.json")
        self.assertTrue(any(r["PartNumber"] == "MH74S03S" and r["GenericPartNumber"] == "74x03" for r in refs))

    def test_incomplete_external_catalog_fails(self):
        import tempfile
        with tempfile.TemporaryDirectory() as tmp:
            fake = Path(tmp)/"7400_series_ic_overview.json"
            fake.write_text("[]", encoding="utf-8")
            run = subprocess.run([sys.executable, "scripts/check_overview.py", "--crossref", str(fake)],
                                 cwd=ROOT, capture_output=True)
            self.assertNotEqual(run.returncode, 0)
            self.assertIn(b"74x00", run.stderr)


if __name__ == "__main__":
    unittest.main()
