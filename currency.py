import requests
import os

api_key = os.environ.get('CURRENCY_API_KEY')
base_url = "https://api.currencyfreaks.com/v2.0/rates/latest"

# most open API accepts USD as base.
from_currency = input("Enter the currency you have:(EG: USD):").upper()
to_currency = input("Enter the currency you want to convert to:(Eg: INR):").upper()
amount = float(input("Amount: "))

params = {
   "apikey" : api_key,
   "base": from_currency,
   "symbols": to_currency
}

response = requests.get(base_url,params=params)

if response.status_code == 200:
   data = response.json()
   
   rate = float(data["rates"][to_currency])
   result = amount * rate

   print(f"{amount} {from_currency} = {result:.2f} {to_currency}")

else:
    print("Status:", response.status_code)
    print("Response:", response.text)