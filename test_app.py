import unittest

import app


class ExampleTests(unittest.TestCase):
    def test_example(self):
        row = {"name": "A", "impact": "high", "human_review": "false"}
        self.assertEqual(app.assess([row])["A"]["gaps"], ["assign owner", "add human review"])
        with self.assertRaises(ValueError):
            app.assess([row, row])
        with self.assertRaises(ValueError):
            app.assess([dict(row, impact="unknown")])
