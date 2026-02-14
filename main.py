import requests
from json import JSONDecodeError


URL = "https://open.er-api.com/v6/latest/USD"


def care_json_loader(url, timeout):
    try:
        response = requests.get(url, timeout=timeout)
        response.raise_for_status()

        content_type = response.headers.get('Content-Type','').lower()
        if not 'application/json' in content_type:
            print('тип кантента не json: ',content_type)
            return None

        data = response.json()
        return data

    except (ValueError,JSONDecodeError) as e:
        print('ошыбка',e)
        return None
    except requests.HTTPError as e:
        print('ошыбка',e)
        return None
    except requests.RequestException as e:
        print('ошыбка',e)
        return None


def show_rates(data):
    if not data:
        print('файл не получен')
        return

    rates = data.get('rates',{})

    print('курс валют')
    print('USD:',rates.get('USD',''))
    print('EUR:',rates.get('EUR',''))
    print('AMD:',rates.get('AMD',''))


def main():
    show_rates(care_json_loader(URL, 10))

if __name__ == '__main__':
    main()