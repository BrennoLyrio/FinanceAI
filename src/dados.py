import yfinance as yf


def buscar_dados_empresa(ticker: str) -> dict:
    try:
        acao = yf.Ticker(ticker)
        info = acao.info

        return {
            "nome": info.get("longName"),
            "setor": info.get("sector"),
            "preco_atual": info.get("currentPrice"),
            "pl": info.get("trailingPE"),
            "dividend_yield": info.get("dividendYield"),
            "roe": info.get("returnOnEquity"),
            "valor_mercado": info.get("marketCap"),
        }
    except Exception as e:
        return {"erro": f"Erro ao buscar dados de {ticker}: {e}"}
