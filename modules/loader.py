import pandas as pd
import io, os

def lee_hotu(file_bytes=None):
    if file_bytes:
        xls = pd.ExcelFile(io.BytesIO(file_bytes))
        nome_arquivo = "Upload de ficheiru"
    else:
        pasta = "dataset"
        if not os.path.exists(pasta):
            os.makedirs(pasta, exist_ok=True)
            return None, None
        arquivos = [f for f in os.listdir(pasta) if f.endswith(".xlsx") or f.endswith(".xls")]
        if not arquivos:
            return None, None
        caminho = os.path.join(pasta, arquivos[0])
        nome_arquivo = arquivos[0]
        xls = pd.ExcelFile(caminho)
    
    dadus = {}
    for folha in xls.sheet_names:
        dadus[folha] = pd.read_excel(xls, sheet_name=folha)
    return nome_arquivo, dadus