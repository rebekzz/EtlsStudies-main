import os

def carregar_api(df):
    pasta = "dados_saidos_da_api"
    if not os.path.exists(pasta):
        os.makedirs(pasta)
    df.to_csv(os.path.join(pasta, 'countries_data.csv'), index=False)