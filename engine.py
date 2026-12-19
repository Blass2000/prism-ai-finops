from decimal import Decimal

def estimate(input_tokens: int, output_tokens: int, input_rate: str, output_rate: str, elapsed_days: int, month_days: int, budget: str) -> dict:
    rates = [Decimal(input_rate), Decimal(output_rate), Decimal(budget)]
    if any(not x.is_finite() or x < 0 for x in rates):
        raise ValueError("Rates and budget must be finite and nonnegative")
    if any(type(x) is not int or x < 0 for x in (input_tokens, output_tokens)) or not (1 <= elapsed_days <= month_days <= 31):
        raise ValueError("Invalid usage or reporting period")
    cost = (input_tokens * rates[0] + output_tokens * rates[1]) / Decimal(1000000)
    forecast = cost * month_days / elapsed_days
    return {"cost_usd": cost, "forecast_usd": forecast, "over_budget": forecast > rates[2]}
