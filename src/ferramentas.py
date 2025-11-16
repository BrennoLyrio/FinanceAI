from dados import buscar_dados_empresa

def avaliar_empresa(ticker: str) -> str:
    dados = buscar_dados_empresa(ticker)

    if "erro" in dados:
        return dados["erro"]

    resposta = f"""
 Avaliação de {dados['nome']} ({ticker.upper()})
----------------------------------------
 Setor: {dados['setor']}
 Preço atual: R$ {dados['preco_atual']}
 P/L: {dados['pl']}
 Dividend Yield: {round(dados['dividend_yield'] * 100, 2) if dados['dividend_yield'] else 'N/A'}%
 ROE: {round(dados['roe'] * 100, 2) if dados['roe'] else 'N/A'}%
 Valor de mercado: R$ {round(dados['valor_mercado'] / 1e9, 2)} bi
"""
    return resposta.strip()

def detectar_comando(user_input: str):
    if "avaliar" in user_input.lower() or "analisar" in user_input.lower():
        palavras = user_input.split()
        for p in palavras:
            if p.isalpha() and len(p) >= 4:
                return "avaliar", p.upper()
    return None, None
