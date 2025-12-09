# MGF/info.py

# importações de bibliotecas externas
import os
from dotenv import load_dotenv
from pathlib import Path


def info_api():
    apiname  = os.environ.get("API_NAME")
    apiversion = os.environ.get("API_VERSION") 
    apidescription = os.environ.get("API_DESCRIPTION")

    print(f"API Info - Nome: {apiname}, Versão: {apiversion}, Descrição: {apidescription}")

    return {
        "nome": apiname,
        "versao": apiversion,
        "descricao": apidescription
    }
