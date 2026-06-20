import sys, tempfile, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parents[1] / "src"))
from review_analyzer.config import SAMPLE_RECORDS
from review_analyzer.reports import export_csv, export_excel, export_html, export_pdf
from review_analyzer.service import BusinessService
from review_analyzer.storage import JsonRepository

class ProjectTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.service = BusinessService(JsonRepository(self.root / "records.json"))

    def tearDown(self): self.temp.cleanup()

    def test_sample_workflow_and_reports(self):
        records = self.service.replace_all(SAMPLE_RECORDS)
        self.assertEqual(len(records), len(SAMPLE_RECORDS))
        self.assertTrue(self.service.summary())
        export_csv(records, self.root / "report.csv")
        export_excel(records, self.service.summary(), self.root / "report.xlsx")
        export_html(records, self.service.summary(), self.root / "report.html")
        export_pdf(records, self.root / "report.pdf")
        for name in ("report.csv","report.xlsx","report.html","report.pdf"):
            self.assertGreater((self.root / name).stat().st_size, 20)

    def test_missing_field_is_rejected(self):
        with self.assertRaises(ValueError): self.service.prepare({})

    def test_special_feature(self):
        from review_analyzer.features import analyze
        self.assertGreater(analyze("excellent friendly service"), 0)
        self.assertLess(analyze("slow poor service"), 0)

if __name__ == "__main__": unittest.main()
