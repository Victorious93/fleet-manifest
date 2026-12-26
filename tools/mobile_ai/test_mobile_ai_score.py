import io
import unittest

from mobile_ai_score import FIELDS, score


class ScoreTests(unittest.TestCase):
    def read(self, rows):
        return score(io.StringIO(",".join(FIELDS) + "\n" + rows))

    def test_failures_missing_and_zero(self):
        result = self.read("extract,1,pass,0,5,100\nextract,2,crash,120,,\nextract,3,pass,20,7,\n")
        self.assertEqual(result["draft"]["missing"], 5)
        self.assertEqual(result["extract"]["missing"], 2)
        self.assertEqual(result["extract"]["passed_of_five"], 2)
        metrics = result["extract"]["successful_runs"]
        self.assertEqual(metrics["first_token_ms"], {"median": 10, "n": 2})
        self.assertEqual(metrics["peak_mib"]["n"], 1)

    def test_unsupported_is_explicit(self):
        result = self.read("".join(f"tool,{i},unsupported,,,\n" for i in range(1, 6)))
        self.assertEqual(result["tool"]["counts"], {"unsupported": 5})

    def test_bad_input(self):
        for row in ("draft,1,pass,,,\ndraft,1,fail,,,", "tool,1,unsupported,,,",
                    "tool,1,pass,NaN,,", "tool,1,pass,,-1,", "tool,1,pass,,,1,extra",
                    "draft,6,pass,,,", "draft,2,unknown,,,", "bad,2,pass,,,"):
            with self.subTest(row=row), self.assertRaises(ValueError):
                self.read(row)


if __name__ == "__main__":
    unittest.main()
