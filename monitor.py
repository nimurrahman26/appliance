import requests

def get_usd_bdt():
    try:
        url = "https://open.er-api.com/v6/latest/USD"
        return requests.get(url).json()["rates"]["BDT"]
    except:
        return 120


def get_market_data():
    return {
        "steel": 950,
        "aluminum": 2700,
        "copper": 8800
    }