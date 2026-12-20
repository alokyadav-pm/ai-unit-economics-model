# Research Note: When a Cheaper AI Model Makes Your Product More Expensive

## Executive Thesis
Product teams routinely optimize **cost per 1M tokens** in isolation. In enterprise financial workflows, raw token spend is often dwarfed by **retry amplification** and **human-in-the-loop escalation costs**.

## Controlled Synthetic Comparison (100,000 Monthly Tasks @ $0.12/task)
| Metric | Cheap Fast Model ($0.004/call) | Cascaded Guarded Model ($0.012/call) |
| :--- | :---: | :---: |
| Task Success Rate | 72% | **96%** |
| Human Escalation Rate (@ $0.45/review) | 18% | **3%** |
| Inference Cost / Task (incl. retries) | $0.0062 | $0.0125 |
| Human Escalation Cost / Task | **$0.0810** | **$0.0135** |
| **Cost per Successful Task** | **$0.1211** | **$0.0271** |
| **Quality-Adjusted Gross Margin** | **14.8% (Unviable)** | **65.8% (SaaS-Grade)** |

## PM Takeaway
Never approve a model downgrade on token price alone. Gate every model switch on **Cost per Successful Task** and **Quality-Adjusted Gross Margin** (verified automatically in `tests/test_quality_adjusted_economics.py`).
