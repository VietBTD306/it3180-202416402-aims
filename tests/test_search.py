import unittest

from aims.dvd import DigitalVideoDisc
from aims.search import search_by_title


class TestSearchTitle(unittest.TestCase):
    def test_search_by_title_case_insensitive(self):
        items = [
            DigitalVideoDisc("The Lion King", "Animation", cost=19.95),
            DigitalVideoDisc("Star Wars", "Science Fiction", cost=24.95),
        ]
        result = search_by_title(items, "lion")
        self.assertEqual([d.title for d in result], ["The Lion King"])
        result_upper = search_by_title(items, "STAR")
        self.assertEqual([d.title for d in result_upper], ["Star Wars"])

    def test_search_by_title_no_match(self):
        items = [DigitalVideoDisc("The Lion King", "Animation", cost=19.95)]
        self.assertEqual(search_by_title(items, "matrix"), [])


if __name__ == "__main__":
    unittest.main()
