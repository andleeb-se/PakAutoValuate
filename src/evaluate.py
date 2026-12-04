import numpy as np
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score


def evaluate(y_true_pkr, y_pred_pkr, name=""):
    """Metrics: MAE, RMSE, R2 (on PKR), R2 (on log price), median % error."""
    y_true = np.asarray(y_true_pkr, dtype=float)
    y_pred = np.asarray(y_pred_pkr, dtype=float)
    return {
        "model": name,
        "MAE_PKR": round(mean_absolute_error(y_true, y_pred)),
        "RMSE_PKR": round(float(np.sqrt(mean_squared_error(y_true, y_pred)))),
        "R2_PKR": round(r2_score(y_true, y_pred), 4),
        "R2_log": round(r2_score(np.log(y_true), np.log(y_pred)), 4),
        "median_pct_error": round(float(np.median(np.abs(y_pred - y_true) / y_true) * 100), 2),
    }


def deal_verdict(asking, estimate, limit=0.10):
    """Great Deal / Fair Price / Overpriced (10% rule)."""
    if asking < estimate * (1 - limit):
        return "Great Deal"
    if asking > estimate * (1 + limit):
        return "Overpriced"
    return "Fair Price"
