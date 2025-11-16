from chat import generate_response
from data_retriever.app import select_from_sector
from utils.app import calcular_media_debt_to_equity, calcular_media_liquidez_corrente


def menu_select():
    sectors_dict = {
        1: "Utilities",
        2: "Telecommunications",
        3: "Technology",
        4: "Real Estate",
        5: "Miscellaneous",
        6: "Industrials",
        7: "Health Care",
    }

    print("Selecione o setor da sua empresa:")
    for key, value in sectors_dict.items():
        print(f"{key}: {value}")

    try:
        sector_choice = int(input("Digite o número do setor: "))
        sector_name = sectors_dict[sector_choice]
    except (ValueError, KeyError):
        print("Setor inválido. Tente novamente.")
        return
    
    symbols = select_from_sector(sector_name)
    current_liquidity = input("Liquidez Corrente: ")
    debt_to_equity = input("DebtToEquity: ")

    generate_response(current_liquidity, calcular_media_liquidez_corrente(symbols), debt_to_equity, calcular_media_debt_to_equity(symbols))

