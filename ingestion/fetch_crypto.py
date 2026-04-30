import requests
from datetime import datetime

def fetch_crypto():
    url = "https://api.coingecko.com/api/v3/simple/price"
    
    params = {
        "ids": "bitcoin,ethereum",
        "vs_currencies": "usd"
    }

    response = requests.get(url, params=params)
    data = response.json()

    print("API response:", data)  # debug

    result = []

    for coin in data:
        result.append({
            "coin": coin,
            "price": data[coin]["usd"],
            "timestamp": datetime.utcnow()
        })

    return result


if __name__ == "__main__":
    prices = fetch_crypto()
    print(prices)