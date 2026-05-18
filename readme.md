# ChronoDB

ChronoDB is an experimental functional calculus database engine that stores data as continuous mathematical functions over time instead of traditional rows.

---

# Core Concept

Instead of storing:

| Time | Balance |
|------|----------|
| 0 | 1000 |
| 5 | 1500 |
| 10 | 2000 |

ChronoDB models state as:

f(t) = a0 + a1t + a2t² + ...

Queries evaluate integrals over temporal ranges.

---

# Features

- Continuous temporal storage
- Polynomial-based state modeling
- Numerical integration engine
- Predictive forecasting
- Temporal anomaly detection
- Function visualization
- Console timeline traversal
- FastAPI integration
- WAL durability logging
- Transaction manager

---

# Installation

```bash
pip install -r requirements.txt