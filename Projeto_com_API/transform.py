import pandas as pd

def arrumando_a_api(raw_data_na_api):
    data = []
    for country in raw_data_na_api:
        name_all = country.get('name', {})#objeto que abre o campo name, que tem os campos common, official e nativeName
        country_common = name_all.get('common', 'N/A')
        official = name_all.get('official', 'N/A')
        native_name_obj = name_all.get('nativeName', {})#objeto que abre o campo nativeName, que tem os campos de cada idioma, e dentro de cada idioma tem os campos common e official
        primeiro_idioma = list(native_name_obj.values())[0] if native_name_obj else {}
        native_name_common = primeiro_idioma.get('common', 'N/A')
        native_name_official = primeiro_idioma.get('official', 'N/A')
        currencies_obj = country.get('currencies', {})#objeto que abre o campo currencies, que tem os campos de cada moeda, e dentro de cada moeda tem os campos name e symbol
        primeiro_currency = list(currencies_obj.values())[0] if currencies_obj else {}
        currency_name = primeiro_currency.get('name', 'N/A')
        currency_symbol = primeiro_currency.get('symbol', 'N/A')
        capital = country.get('capital', ['N/A'])[0] if country.get('capital') else 'N/A'

        data.append({
            'country_common': country_common,
            'official': official,
            'native_name_common': native_name_common,
            'native_name_official': native_name_official,
            'currency_name': currency_name,
            'currency_symbol': currency_symbol,
            'capital': capital
        })
    df = pd.DataFrame(data)
    return df
