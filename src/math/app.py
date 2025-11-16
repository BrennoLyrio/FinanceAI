from data_retriever.app import get_liquidez_corrente_params_from_symbol

def calcular_liquidez_corrente(symbol):
    vals = get_liquidez_corrente_params_from_symbol(symbol)