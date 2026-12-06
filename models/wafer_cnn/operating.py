"""CNN decision rules: default argmax vs escape-averse (see VERIFICATION W6)."""
import numpy as np
from config import WM_CLASSES

NONE = WM_CLASSES.index("none")


def decide(probs, t_none):
    """Call 'none' only if P(none) >= t_none; otherwise the most likely DEFECT class.
    t_none = 0 reproduces plain argmax only when 'none' is the argmax; argmax itself is the default point."""
    p = probs.clone()
    is_none = p[:, NONE] >= t_none
    p[:, NONE] = -1
    out = p.argmax(1)
    out[is_none] = NONE
    return out


def escape_stats(y_true, y_pred):
    """escapes = real defects called 'none' (missed); false alarms = clean wafers called a defect."""
    y_true, y_pred = np.asarray(y_true), np.asarray(y_pred)
    d = y_true != "none"
    return {"defect_wafers": int(d.sum()), "escapes": int((d & (y_pred == "none")).sum()),
            "escape_rate": float((d & (y_pred == "none")).sum() / d.sum()),
            "clean_wafers": int((~d).sum()), "false_alarms": int((~d & (y_pred != "none")).sum()),
            "false_alarm_rate": float((~d & (y_pred != "none")).sum() / (~d).sum())}
