import unittest
from scripts.fetch_ted import UAEListCards, uae_date

SAMPLE = """
<div class="mof-dpp-table">
<table><thead><tr><th>RFQ Number</th><th>Entity Name</th><th>Title</th><th>Open Date</th><th>Close Date</th><th>Link</th></tr></thead>
<tbody><tr class="mof-table__row">
<td>13450</td>
<td id="13450">Ministry of Health and Community Protection - (110/16895)</td>
<td>Social media and Creative Services RFP</td>
<td>16/12/2026 3:22:25 PM</td>
<td>08/01/2027 11:00:00 AM</td>
<td><a id="link-13450" href="https://procurement.gov.ae/page.aspx/en/bpm/process_manage_extranet/13450">Click here</a></td>
</tr></tbody></table></div>
"""

class UAEParserTests(unittest.TestCase):
    def test_parses_official_ajax_table_row(self):
        parser = UAEListCards()
        parser.feed(SAMPLE)
        self.assertEqual(len(parser.cards), 1)
        card = parser.cards[0]
        self.assertEqual(card["number"], "13450")
        self.assertEqual(card["title"], "Social media and Creative Services RFP")
        self.assertIn("Ministry of Health", card["entity"])
        self.assertEqual(uae_date(card["open"]), "2026-12-16")
        self.assertEqual(uae_date(card["close"]), "2027-01-08")
        self.assertEqual(card["url"], "https://procurement.gov.ae/page.aspx/en/bpm/process_manage_extranet/13450")

    def test_empty_close_date_is_allowed_but_unknown_format_is_not(self):
        self.assertEqual(uae_date(""), "")
        with self.assertRaises(RuntimeError):
            uae_date("date not provided")

if __name__ == "__main__":
    unittest.main()
