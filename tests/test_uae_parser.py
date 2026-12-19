import unittest
from scripts.fetch_ted import UAEListCards, uae_date

SAMPLE = """
<div class="mof-dpp-list__item">
  <div><p class="mof-dpp-list__item__title">Social media and Creative Services RFP</p></div>
  <div><p>13450</p></div>
  <div><span class="mof-button">Ministry of Health and Community Protection - (110/16895)</span></div>
  <div><ul>
    <li>Open Date 16/12/2026 3:22:25 PM</li>
    <li>Close Date 08/01/2027 11:00:00 AM</li>
    <li>Link <a href="https://procurement.gov.ae/page.aspx/en/bpm/process_manage_extranet/13450">Click here</a></li>
  </ul></div>
</div>
"""

class UAEParserTests(unittest.TestCase):
    def test_parses_official_listing_card(self):
        parser = UAEListCards()
        parser.feed(SAMPLE)
        self.assertEqual(len(parser.cards), 1)
        card = parser.cards[0]
        self.assertEqual(card["number"], "13450")
        self.assertEqual(card["title"], "Social media and Creative Services RFP")
        self.assertIn("Ministry of Health", card["entity"])
        self.assertEqual(uae_date(card["open"]), "2026-12-16")
        self.assertEqual(uae_date(card["close"]), "2027-01-08")
        self.assertEqual(
            card["url"],
            "https://procurement.gov.ae/page.aspx/en/bpm/process_manage_extranet/13450",
        )

    def test_rejects_unknown_date_format(self):
        with self.assertRaises(RuntimeError):
            uae_date("date not provided")

if __name__ == "__main__":
    unittest.main()
