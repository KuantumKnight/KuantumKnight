"""Offline checks for the profile refresh."""

import unittest
from unittest.mock import patch

import build
import lib


class ProfileTest(unittest.TestCase):
    def test_calendar_attribute_order(self):
        html = ('<td data-level="4" data-date="2026-01-01"></td>'
                '<td data-date="2026-01-02" data-level="0"></td>')
        with patch.object(lib, "_req", return_value=html):
            self.assertEqual(lib._scrape_contributions(), [
                {"date": "2026-01-01", "level": 4},
                {"date": "2026-01-02", "level": 0},
            ])

    def test_outage_preserves_both_activity_images(self):
        with (
            patch.object(lib, "_CACHE", None),
            patch.object(lib, "_api", return_value=None),
            patch.object(lib, "_scrape_contributions", return_value=None),
            patch.object(build, "write_svg") as write,
        ):
            build.main()
            self.assertEqual([call.args[0] for call in write.call_args_list], ["assets/chips.svg"])
