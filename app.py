import requests
from models import Currency

BASE_URL = 'https://economia.awesomeapi.com.br/last/'

def get_user_currencies():
    currency_destiny = input('Type origin currency code (ex: BRL): ')
    currency_origin = input('Type destiny currency code (ex: USD): ')
    return currency_origin, currency_destiny

def convert_data(origin, destiny):
    pair = f'{origin}-{destiny}'
    url = f'{BASE_URL}{pair}'

    print(url)

    try:
        response = requests.get(url)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f'ERRO: {e}')
        return None

def main():
    origin, destiny = get_user_currencies()
    api_data = convert_data(origin, destiny)

    if not api_data:
        return

    dinamic_key = f'{origin}{destiny}'

    if dinamic_key in api_data:
        currency_data = api_data[dinamic_key]
    else:
        currency_data = list(api_data.values())[0]

    currency = Currency.model_validate(currency_data)

    print(f'Currency: {currency.name}')
    print(f'{currency.codein} - {currency.code}')

    print(f'Compra: R$ {currency.bid:.2f}')
    print(f'Máxima: R$ {currency.high:.2f}')

if __name__ == '__main__':
    main()
