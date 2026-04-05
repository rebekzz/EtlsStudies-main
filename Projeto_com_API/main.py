from extract import extraindo_dados_api
from transform import arrumando_a_api
from load import carregar_api

def roda_etl():
    dados_extraidos = extraindo_dados_api()
    dados_arrumados_api = arrumando_a_api(dados_extraidos)
    carregar_api(dados_arrumados_api)
if __name__ == "__main__":
    roda_etl()