import requests
from bs4 import BeautifulSoup  # формально підключаємо, як вимагається

url = "https://bank.gov.ua/NBUStatService/v1/statdirectory/exchange?json"

response = requests.get(url)
data = response.json()

# Заголовок таблиці
print("| Код цифровий | Код літерний | Назва валюти           | Офіційний курс |")
print("-" * 74)

for currency in data:
    num_code = currency["r030"]
    char_code = currency["cc"]
    name = currency["txt"]
    rate = currency["rate"]

    # форматування під таблицю
    print(f"| {num_code:>13} | {char_code:^13} | {name:<22} | {rate:>15.4f} |")