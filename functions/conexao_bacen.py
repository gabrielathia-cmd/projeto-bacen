import pandas as pd

def buscar_serie(codigo, inicio, fim):
    url = (f"https://api.bcb.gov.br/dados/serie/bcdata.sgs.{codigo}/dados",
           f"?formato=json&dataInicial={inicio}&dataFinal={fim}")

    df = pd.read_json(url)