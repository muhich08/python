import requests
from pprint import pprint

def convert_currency(amount: int, from_currency: str, to_currency: str):
    url = f"https://api.frankfurter.app/latest?amount={amount}&from={from_currency}&to={to_currency}"
    response = requests.get(url)
    data = response.json()
    return data.get("rates")