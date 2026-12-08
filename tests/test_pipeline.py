import unittest

from src.pipeline import SAMPLE_RAW_ORDERS, clean_orders, daily_region_summary


class PipelineTests(unittest.TestCase):
    def test_clean_orders_deduplicates_and_rejects_invalid_rows(self):
        orders = clean_orders(SAMPLE_RAW_ORDERS)
        self.assertEqual([order.order_id for order in orders], ["1001", "1002", "1003"])

    def test_daily_region_summary(self):
        summary = daily_region_summary(clean_orders(SAMPLE_RAW_ORDERS))
        self.assertEqual(summary[0]["region"], "East")
        self.assertEqual(summary[0]["order_count"], 2)
        self.assertAlmostEqual(summary[0]["revenue"], 189.49)


if __name__ == "__main__":
    unittest.main()
