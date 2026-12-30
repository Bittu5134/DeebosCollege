"""Check the category keys used for cutoff lookups without querying a database."""

import unittest

from app.crud import get_target_category_for_college


class QuotaCategoryTests(unittest.TestCase):
    def test_nit_home_and_other_state(self):
        college = "National Institute of Technology Patna"
        self.assertEqual(get_target_category_for_college(college, " bIHAr ", "OPEN"), "HS_OPEN")
        self.assertEqual(get_target_category_for_college(college, "Goa", "OPEN"), "OS_OPEN")

    def test_special_state_prefixes(self):
        cases = [
            ("NIT Goa", "Goa", "GO_OPEN"),
            ("NIT Goa", "Bihar", "OS_OPEN"),
            ("NIT Srinagar", "Jammu and Kashmir", "JK_OPEN"),
            ("NIT Srinagar", "Ladakh", "LA_OPEN"),
            ("NIT Srinagar", "Bihar", "OS_OPEN"),
        ]
        for college, state, expected in cases:
            with self.subTest(college=college, state=state):
                self.assertEqual(get_target_category_for_college(college, state, "OPEN"), expected)

    def test_iit_and_iiit_keep_the_base_category(self):
        for college in ("IIT Patna", "IIIT Bhagalpur", "Indian Institute of Technology Patna"):
            with self.subTest(college=college):
                self.assertEqual(get_target_category_for_college(college, "Bihar", "SC"), "SC")
