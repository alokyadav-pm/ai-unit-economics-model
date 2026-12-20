"""Quality-Adjusted AI Unit Economics Engine (v2.0.0).
Demonstrates why a cheaper LLM with lower task success and higher human escalations can reduce gross margin.
"""
def simulate_quality_adjusted_unit_economics(
    monthly_tasks: int,
    price_per_task_usd: float,
    cost_per_call_usd: float,
    task_success_rate: float,
    avg_retries_on_failure: float,
    human_escalation_rate: float,
    human_review_cost_usd: float,
    fixed_infra_monthly_usd: float = 1500.0,
) -> dict:
    effective_calls_per_task = 1.0 + (1.0 - task_success_rate) * avg_retries_on_failure
    inference_cost_per_task = cost_per_call_usd * effective_calls_per_task
    escalation_cost_per_task = human_escalation_rate * human_review_cost_usd
    total_variable_cost_per_task = inference_cost_per_task + escalation_cost_per_task
    cost_per_successful_task = total_variable_cost_per_task / max(0.01, task_success_rate)

    monthly_revenue = monthly_tasks * price_per_task_usd
    monthly_cogs = monthly_tasks * total_variable_cost_per_task + fixed_infra_monthly_usd
    gross_profit = monthly_revenue - monthly_cogs
    gross_margin_pct = round((gross_profit / monthly_revenue) * 100.0, 2) if monthly_revenue > 0 else 0.0

    contribution_per_task = price_per_task_usd - total_variable_cost_per_task
    breakeven_tasks = int(fixed_infra_monthly_usd / contribution_per_task) + 1 if contribution_per_task > 0 else None

    return {
        "inference_cost_per_task_usd": round(inference_cost_per_task, 4),
        "escalation_cost_per_task_usd": round(escalation_cost_per_task, 4),
        "total_variable_cost_per_task_usd": round(total_variable_cost_per_task, 4),
        "cost_per_successful_task_usd": round(cost_per_successful_task, 4),
        "monthly_revenue_usd": round(monthly_revenue, 2),
        "monthly_cogs_usd": round(monthly_cogs, 2),
        "quality_adjusted_gross_margin_pct": gross_margin_pct,
        "breakeven_monthly_tasks": breakeven_tasks,
    }
