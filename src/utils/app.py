from data_retriever.app import get_liquidez_corrente_params_from_symbol

def calcular_media_liquidez_corrente(symbols):
    soma_liquidez_corrente = 0

    for symbol in symbols:
        vals = get_liquidez_corrente_params_from_symbol(symbol)
        if len(vals) > 0 and vals[0][2] and vals[0][3]: 
            soma_liquidez_corrente += (vals[0][2] / vals[0][3])

    media_liquidez_corrente = soma_liquidez_corrente/len(symbols)
    return str(media_liquidez_corrente)

def calcular_media_debt_to_equity(symbols):
    soma_debt_to_equity = 0

    for symbol in symbols:
        vals = get_liquidez_corrente_params_from_symbol(symbol)
        if len(vals) > 0 and vals[0][4]: 
            soma_debt_to_equity += (vals[0][4])

    media_soma_debt_to_equity = soma_debt_to_equity/len(symbols)
    return str(media_soma_debt_to_equity)
