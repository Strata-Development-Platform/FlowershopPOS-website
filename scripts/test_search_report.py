"""Use anonymous fixtures rather than recording real visitors in the repository."""
import contextlib
from io import StringIO
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from search_report import bucket, compare, load


class ReportTests(unittest.TestCase):
    def test_category(self):
        self.assertEqual(bucket('Flower Shop POS vs Floranext'), 'Competitor')
        self.assertEqual(bucket('Hana POS alternatives'), 'Competitor')
        self.assertEqual(bucket('Flower shop POS system'), 'Category or brand')
        self.assertEqual(bucket('flowershop-pos.com'), 'Explicit brand')
        self.assertEqual(bucket('florist software for deliveries'), 'Other searches')

    def test_aggregate_without_private_values(self):
        with TemporaryDirectory() as tmp:
            folder = Path(tmp)
            (folder/'Queries.csv').write_text('Top queries,Clicks,Impressions\nprivate@example.com,1,"1,000"\nflower delivery,1,0\n')
            (folder/'Pages.csv').write_text('Top pages,Clicks,Impressions\nhttps://flowershop-pos.com/pricing.html?secret=123,4,10\nhttps://flowershop-pos.com/private,0,0\n')
            rows = load(folder)
            self.assertEqual(rows['Queries','Other searches'], [2, 1000])
            self.assertEqual(rows['Pages','/pricing.html'], [4, 10])
            report = StringIO()
            with contextlib.redirect_stdout(report):
                compare({}, rows)
            self.assertIn('0.20%',report.getvalue())
            self.assertNotIn('secret',report.getvalue())
            self.assertNotIn('private',report.getvalue())


if __name__ == '__main__':
    unittest.main()
