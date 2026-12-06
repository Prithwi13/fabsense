"""Review-budget decision rule for the SECOM risk score (see VERIFICATION D5)."""
import numpy as np

BUDGETS = (0.05, 0.10, 0.20)
REVIEW_BUDGET = 0.10   # operational choice fixed in advance (not tuned): engineers can review 1 run in 10


def at_budget(y, p, b):
    """Flag the top b share of runs by risk. Random review would catch b of the failures (lift 1)."""
    y, p = np.asarray(y), np.asarray(p)
    k = max(1, int(round(b * len(y))))
    top = np.argsort(-p, kind="stable")[:k]
    rec = float(y[top].sum() / max(1, y.sum()))
    prec = float(y[top].mean())
    return {"budget": b, "flagged": k, "caught": int(y[top].sum()), "recall": rec, "precision": prec,
            "lift": prec / max(y.mean(), 1e-12)}
