"""Weekly store forecasts with expanding-window model selection."""

import math
import numpy as np


def positive(v):
    v = float(v)
    if not 0 <= v <= 1e7:
        raise ValueError("Sales and stock must be non-negative and at most ten million")
    return v


def predict(x):
    slope, intercept = np.polyfit(np.arange(len(x)), x, 1)
    return np.array([x[-1], np.mean(x[-4:]), x[-4], max(0, intercept + slope * len(x))])


def forecast(series):
    values = np.array([positive(v) for v in series])
    if not 12 <= len(values) <= 156:
        raise ValueError("Use 12–156 consecutive weeks per store")
    predictions = np.array([predict(values[:i]) for i in range(6, len(values))])
    errors = values[6:, None] - predictions
    mae = np.abs(errors).mean(axis=0)
    winner = int(mae.argmin())
    names = ["Last week", "Four-week mean", "Four-week cycle", "Linear trend"]
    buffer = max(0, float(np.quantile(errors[:, winner], 0.9)))
    return names[winner], float(predict(values)[winner]), buffer, float(mae[winner])


def analyze(data):
    stores, uplift = data["stores"], float(data["uplift_pct"])
    if (
        not isinstance(stores, list)
        or not 1 <= len(stores) <= 30
        or not -100 <= uplift <= 300
    ):
        raise ValueError("Provide 1–30 stores and uplift from -100 to 300 percent")
    rows, names = [], set()
    for store in stores:
        name = store["name"].strip()
        if (
            not name
            or name.casefold() in names
            or not isinstance(store["weekly"], list)
        ):
            raise ValueError("Supply distinct store names and weekly lists")
        names.add(name.casefold())
        model, base, buffer, mae = forecast(store["weekly"])
        stock = positive(store["on_hand"])
        price, cost = positive(store["price"]), positive(store["cost"])
        units = math.ceil(round(base * (1 + uplift / 100), 6))
        order = max(0, math.ceil(round(units + buffer - stock, 6)))
        rows.append(
            [
                name,
                model,
                round(mae, 2),
                units,
                round(buffer, 1),
                order,
                round(units * (price - cost), 2),
            ]
        )
    metrics = {
        "Next week": sum(r[3] for r in rows),
        "Order units": sum(r[5] for r in rows),
        "Gross margin ₹": round(sum(r[6] for r in rows), 2),
    }
    return {
        "metrics": metrics,
        "columns": [
            "Store",
            "Method",
            "Validation MAE",
            "Units",
            "Buffer",
            "Order",
            "Margin ₹",
        ],
        "rows": rows,
        "note": "One SKU per run. Uplift is a scenario. Margin assumes every projected unit sells. Buffer uses the 90th percentile of validation residuals.",
    }
