# MINHA GESTÃO FINANCEIRA - MGF


# Bibliotecas externas
import os
import logging

from flask import Flask, request, jsonify
from dotenv import load_dotenv
from pathlib import Path

# Carrega as variáveis de ambiente do arquivo .env

_ENV_PATH = Path(__file__).resolve().with_name('.env')
load_dotenv(dotenv_path=str(_ENV_PATH))

apiname  = os.environ.get("API_NAME")
apiversion = os.environ.get("API_VERSION") 
apidescription = os.environ.get("API_DESCRIPTION")

# Bibliotecas internas
from appcadastrardespesas import cadastrar_despesas
from apprelatoriodespesas import relatório_despesas
from appinfo import info_api

app = Flask(__name__)

# Rota para obter informações da API
@app.route('/info', methods=['GET'])
def info():
    app.logger.info("Endpoint /info foi chamado")
    return info_api()

@app.route('/cadastrar_despesas', methods=['POST'])
def cadastrar_despesas_route():
    app.logger.info("Endpoint /cadastrar_despesas foi chamado")
    return cadastrar_despesas()

@app.route('/relatorio_despesas', methods=['GET'])
def relatorio_despesas_route():
    app.logger.info("Endpoint /relatorio_despesas foi chamado")
    return relatório_despesas()

if __name__ == "__main__":
    # código que inicia a aplicação

    print("{} - {}".format(apiname, apiversion, apidescription))

    # Configuração de inicio do servidor Flask
    app.logger.setLevel(logging.INFO)
    app.run(debug=True, port=1028)
