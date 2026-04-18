def forecast_prices(current_price):
    days = list(range(30))

    forecast = []
    for i in days:
        price = current_price * (1 + 0.002 * i)
        forecast.append(price)

    return days, forecast


def trend_signal(forecast):
    if forecast[-1] > forecast[0]:
        return "📈 UPWARD TREND"
    return "📉 STABLE MARKET"