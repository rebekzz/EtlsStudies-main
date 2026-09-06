# Como usar a API REST Countries (guia rápido)

Este arquivo explica, em português, como é o formato de resposta da API "REST Countries" e como consumi-la em Python, com exemplos e observações úteis para quem for usar o código dentro da pasta Projeto_com_API.

Resumo
- Endpoint comum: https://restcountries.com/v3.1/all
- O nível mais externo da resposta é uma lista JSON (colchetes [ ]). Cada item da lista é um dicionário que representa um país.
- Estrutura típica (resumida):

Exemplo (simplificado):
[
  {
    "name": {
      "common": "Brazil",
      "official": "Federative Republic of Brazil",
      "nativeName": { "por": { "common": "Brasil", "official": "República Federativa do Brasil" } }
    },
    "capital": ["Brasília"],
    "currencies": { "BRL": { "name": "Brazilian real", "symbol": "R$" } },
    ...
  },
  { ... },
  ...
]

Por que é importante: a resposta é uma lista, então em Python você deve iterar sobre os elementos (cada elemento é um dicionário/objeto representando um país). Ex.:

for pais in resposta_json:
    # pais é um dicionário => pais.get('name') funciona

Campos úteis e como extrair com segurança
- name: dicionário com chaves como "common", "official" e "nativeName".
  - name.get('common', 'N/A') → nome comum
  - name.get('official', 'N/A') → nome oficial
  - name.get('nativeName', {}) → dicionário com chaves por código de idioma. Para pegar o primeiro idioma disponível (se houver):
      primeiro = list(nativeName.values())[0] if nativeName else {}
      primeiro.get('common', 'N/A')

- capital: normalmente é uma lista de strings (pode faltar). Use algo como:
    capital = country.get('capital', ['N/A'])[0] if country.get('capital') else 'N/A'
  assim você obtém a primeira capital ou 'N/A' se não existir.

- currencies: dicionário onde cada chave é um código de moeda (ex: "BRL") e o valor é outro dicionário com "name" e "symbol".
    primeiro_currency = list(currencies.values())[0] if currencies else {}
    currency_name = primeiro_currency.get('name', 'N/A')
    currency_symbol = primeiro_currency.get('symbol', 'N/A')

Observações sobre dados ausentes e formatos variados
- Nem todos os países têm todos os campos — por isso no código do projeto usamos .get(..., 'N/A') e verificações para evitar KeyError ou IndexError.
- Alguns campos que parecem strings são listas no JSON (ex.: "capital") — sempre confirme o tipo consultando a documentação ou inspecionando o JSON retornado.
- nativeName e currencies usam objetos com chaves dinâmicas (códigos de idioma ou de moeda). Para muitos casos práticos basta pegar o primeiro valor presente.

Exemplo prático em Python (padrão usado no projeto)

import requests
import pandas as pd

resp = requests.get('https://restcountries.com/v3.1/all')
raw = resp.json()  # raw é uma lista de dicionários

records = []
for country in raw:
    name_all = country.get('name', {})
    country_common = name_all.get('common', 'N/A')
    official = name_all.get('official', 'N/A')

    native_name_obj = name_all.get('nativeName', {})
    primeiro_idioma = list(native_name_obj.values())[0] if native_name_obj else {}
    native_name_common = primeiro_idioma.get('common', 'N/A')
    native_name_official = primeiro_idioma.get('official', 'N/A')

    currencies_obj = country.get('currencies', {})
    primeiro_currency = list(currencies_obj.values())[0] if currencies_obj else {}
    currency_name = primeiro_currency.get('name', 'N/A')
    currency_symbol = primeiro_currency.get('symbol', 'N/A')

    capital = country.get('capital', ['N/A'])[0] if country.get('capital') else 'N/A'

    records.append({
        'country_common': country_common,
        'official': official,
        'native_name_common': native_name_common,
        'native_name_official': native_name_official,
        'currency_name': currency_name,
        'currency_symbol': currency_symbol,
        'capital': capital
    })

df = pd.DataFrame(records)

Dicas finais
- Sempre trate a resposta como dados não confiáveis: valide a estrutura antes de acessar chaves aninhadas.
- Para desenvolver e debugar, salve um exemplo do JSON em arquivo e abra no editor — facilita entender casos raros.
- A URL do endpoint pode mudar (filtros, campos retornados). Consulte a documentação oficial em https://restcountries.com/ para detalhes e parâmetros.

---

Arquivo criado para auxiliar quem for usar o módulo em Projeto_com_API. Se quiser, eu também posso:
- adicionar exemplos prontos de chamadas com parâmetros (por região, por nome);
- colocar testes unitários que validam o parsing;
- atualizar docstring do transform.py com um link para este arquivo.
