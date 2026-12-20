# AI Unit Economics & Pricing Simulator

<a href="https://github.com/alokyadav-pm/ai-unit-economics-model/actions/workflows/economics-ci.yml"><img src="https://github.com/alokyadav-pm/ai-unit-economics-model/actions/workflows/economics-ci.yml/badge.svg" alt="AI Margin Invariant Gate" /></a>

A transparent **AI SaaS P&L simulator** proving why traditional flat-rate seat pricing breaks under P95 power-user inference loads—and how **80/20 model cascading + hybrid capacity pricing** protects gross margins.

**Live Interactive Simulator (GitHub Pages):** <a href="https://alokyadav-pm.github.io/ai-unit-economics-model/"><b>Launch AI Unit Economics &amp; 80/20 Cascading App</b></a>

## 1. Problem & Target User
Classic SaaS runs at 80–90% gross margins with near-zero marginal cost. AI-native products carry per-query inference COGS that can push P95 power users deeply negative if priced purely per seat.

## 2. Model-Cascading Router Architecture
```mermaid
flowchart LR
    A["Incoming User Task"] --> B["Complexity & Risk Classifier"]
    B -->|"80% Routine Tasks ($0.60/1M)"| C["Fast Small Model"]
    B -->|"20% Complex / High-Stakes ($9.00/1M)"| D["Frontier Reasoning Model"]
    C --> E["Blended Cost: $0.0103 / Task (-75% COGS)"]
    D --> E
```

## 3. Modeled P50 vs. P95 Margin Comparison (4,500 tokens/task)
| Strategy | Cost / Task | P50 User (400/mo) Margin | P95 Power User (2,400/mo) Margin |
| :--- | :--- | :--- | :--- |
| **Flat Seat ($49) + All-Frontier** | $0.0405 | 58.8% | **-106.5% (Margin Loss)** |
| **Flat Seat ($49) + 80/20 Cascade** | $0.0103 | 83.5% | **41.5% (Compressed)** |
| **Hybrid ($39 + $0.03 overage) + 80/20 Cascade** | $0.0103 | 79.2% | **70.2% (Healthy)** |

## 4. Honest Trade-Offs
- **Trade-off accepted:** Hybrid usage metering adds slight billing complexity vs. flat seats, so free/starter tiers should expose a transparent remaining-credits meter to prevent bill shock.
- **When outcome pricing fits:** Only when outcomes are observable, uniquely attributable, and contractible (e.g., resolved support tickets).

## 5. Run Locally
```bash
python model/unit_economics.py
```

---
*Disclaimer: 100% synthetic personal project created outside working hours on personal hardware. Not affiliated with any current or former employer.*
