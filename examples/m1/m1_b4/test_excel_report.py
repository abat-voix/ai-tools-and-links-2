from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
from xml.etree import ElementTree
from zipfile import ZipFile

from benchmark import Result, make_row, summarize
from excel_report import write_report


class ReportTest(TestCase):
    def test_phases_and_partial_run(self) -> None:
        expected = {"category": "other", "order_id": None}
        tasks = [{"id": "t", "text": "=1+1", "expected": expected}]
        result = Result("local", "ollama", stop_reason="stop",
                        text='{"category":"other","order_id":null,"summary":"Тест"}')
        rows = [make_row(result, phase, "__probe__", 0) for phase in ("probe", "warmup")]
        rows.append(make_row(result, "steady", "t", 1, expected))
        rows.append(make_row(Result("local", "ollama", error="timeout"), "steady", "t", 2, expected))
        with TemporaryDirectory() as folder:
            path = Path(folder) / "report.xlsx"
            for count in (1, 4):
                sample = rows[:count]
                write_report(path, summarize(sample), sample, tasks)
                with ZipFile(path) as archive:
                    totals = ElementTree.fromstring(archive.read("xl/worksheets/sheet1.xml"))
                    calls = ElementTree.fromstring(archive.read("xl/worksheets/sheet2.xml"))
                data = [r for r in calls.findall(".//{*}row") if int(r.attrib["r"]) > 5]
                self.assertEqual(len(data), count)
                self.assertIsNone(calls.find(".//{*}f"))
                self.assertEqual(totals.findtext(".//{*}c[@r='C7']/{*}v"), str(count))
                self.assertEqual(totals.findtext(".//{*}c[@r='E7']/{*}v"), str(max(0, count - 2)))
                quality = totals.findtext(".//{*}c[@r='H7']/{*}v")
                self.assertEqual(quality, "0.5" if count == 4 else None)
