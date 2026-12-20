"""CI Tests proving when a cheaper AI model destroys gross margin via retries and human escalations."""
import unittest
from model.quality_adjusted_economics import simulate_quality_adjusted_unit_economics

class TestQualityAdjustedEconomics(unittest.TestCase):
    def test_cheaper_model_with_high_escalation_has_worse_margin_than_cascaded_model(self):
        cheap_model = simulate_quality_adjusted_unit_economics(
            monthly_tasks=100000, price_per_task_usd=0.12,
            cost_per_call_usd=0.004, task_success_rate=0.72,
            avg_retries_on_failure=2.0, human_escalation_rate=0.18,
            human_review_cost_usd=0.45,
        )
        cascaded_model = simulate_quality_adjusted_unit_economics(
            monthly_tasks=100000, price_per_task_usd=0.12,
            cost_per_call_usd=0.012, task_success_rate=0.96,
            avg_retries_on_failure=1.0, human_escalation_rate=0.03,
            human_review_cost_usd=0.45,
        )
        # Cheaper token model has 3x lower raw call cost, yet WORSE cost per successful task & gross margin!
        self.assertGreater(cheap_model["cost_per_successful_task_usd"], cascaded_model["cost_per_successful_task_usd"])
        self.assertLess(cheap_model["quality_adjusted_gross_margin_pct"], cascaded_model["quality_adjusted_gross_margin_pct"])
        self.assertGreaterEqual(cascaded_model["quality_adjusted_gross_margin_pct"], 65.0)

if __name__ == "__main__":
    unittest.main()
