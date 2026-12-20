"""P50/P95 AI Inference COGS, 80/20 Model Cascading & Hybrid Pricing Simulator (Synthetic)."""
from datetime import datetime, timezone
from pathlib import Path
import sys

# Synthetic blended token rates (per 1M tokens: input + output blended)
FRONTIER_COST_PER_1M = 9.00   # e.g., frontier reasoning model
SMALL_COST_PER_1M = 0.60      # e.g., fast small model
TOKENS_PER_TASK = 4_500       # average prompt + RAG context + output


def cost_per_task(cascade_small_share: float) -> float:
    blended_per_1m = (
        cascade_small_share * SMALL_COST_PER_1M
        + (1.0 - cascade_small_share) * FRONTIER_COST_PER_1M
    )
    return (TOKENS_PER_TASK / 1_000_000) * blended_per_1m


def gross_margin_pct(revenue: float, cogs: float) -> float:
    return round(100.0 * (revenue - cogs) / revenue, 1)


def main() -> int:
    p50_tasks = 400
    p95_tasks = 2_400
    fixed_infra_per_seat = 4.00

    c_frontier = cost_per_task(0.0)   # 100% frontier
    c_cascade = cost_per_task(0.80)   # 80% small / 20% frontier

    scenarios = [
        ("Flat Seat ($49) + All-Frontier", 49.0, 49.0, c_frontier),
        ("Flat Seat ($49) + 80/20 Cascade", 49.0, 49.0, c_cascade),
        ("Hybrid ($39 + $0.03 over 500) + 80/20 Cascade", 39.0, 39.0 + (p95_tasks - 500) * 0.03, c_cascade),
    ]

    rows = []
    hybrid_p95_margin = 0.0
    for name, rev_p50, rev_p95, cpt in scenarios:
        cogs_p50 = fixed_infra_per_seat + p50_tasks * cpt
        cogs_p95 = fixed_infra_per_seat + p95_tasks * cpt
        m_p50 = gross_margin_pct(rev_p50, cogs_p50)
        m_p95 = gross_margin_pct(rev_p95, cogs_p95)
        if "Hybrid" in name:
            hybrid_p95_margin = m_p95
        c_cls = "#0f766e" if m_p95 >= 65 else "#b91c1c"
        rows.append(
            f"<tr><td>{name}</td><td>${cpt:.4f}</td><td>${cogs_p50:.2f} ({m_p50}%)</td>"
            f"<td style='color:{c_cls};font-weight:700'>${cogs_p95:.2f} ({m_p95}%)</td></tr>"
        )

    ts = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    html = (
        "<!doctype html>\n<html lang='en'><head><meta charset='utf-8'>"
        "<title>AI Unit Economics &amp; Margin Simulator</title>"
        "<style>body{font-family:system-ui,sans-serif;max-width:900px;margin:40px auto;color:#0f172a;padding:0 20px}"
        "table{width:100%;border-collapse:collapse;margin:18px 0}"
        "th,td{border-bottom:1px solid #e2e8f0;padding:10px;text-align:left}th{background:#f8fafc}</style></head><body>"
        "<h1>AI SaaS Unit Economics — P50 vs. P95 Gross Margin Simulator</h1>"
        f"<p><strong>Assumptions:</strong> 4,500 tokens/task &nbsp;|&nbsp; P50 = 400 tasks/mo &nbsp;|&nbsp; P95 = 2,400 tasks/mo &nbsp;|&nbsp; <strong>Run:</strong> {ts}</p>"
        "<table><thead><tr><th>Pricing &amp; Routing Strategy</th><th>Cost / Task</th><th>P50 COGS (Margin)</th><th>P95 Power-User COGS (Margin)</th></tr></thead>"
        f"<tbody>{''.join(rows)}</tbody></table></body></html>"
    )
    Path("reports").mkdir(exist_ok=True)
    Path("reports/unit-economics-dashboard.html").write_text(html, encoding="utf-8")

    print(f"FRONTIER COST/TASK: ${c_frontier:.4f} | 80/20 CASCADE COST/TASK: ${c_cascade:.4f}")
    print(f"HYBRID + CASCADE P95 MARGIN: {hybrid_p95_margin}% -> reports/unit-economics-dashboard.html")
    assert hybrid_p95_margin >= 65.0, "Hybrid + Cascade P95 margin fell below 65% target!"
    return 0


if __name__ == "__main__":
    sys.exit(main())
