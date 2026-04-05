import requests

def extraindo_dados_api():
    url_api = "https://restcountries.com/v3.1/all?fields=name,capital,currencies"
    response = requests.get(url_api) #pego a resposta da API utlizando o metodo get do requests
    response.raise_for_status() #serve somente para mostrar caso a API retorne um erro, caso contrário, o código continua normalmente, podendo no futuro utilizare para colocar em um arquivo de logs
    return response.json() #vou utilizar o metodo json para transformar a resposta da API em um dicionário, para facilitar a manipulação dos dados posteriormente 

