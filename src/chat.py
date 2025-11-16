
from ollama import chat
from ollama import ChatResponse
from pymongo import MongoClient

def fetch_balanco_patrimonial_data():
    """
    Conecta ao MongoDB em localhost:27017 e busca todos os dados da collection 'balanco_patrimonial'.
    Exibe imediatamente os registros encontrados.
    """
    # Substitua 'seu_banco' pelo nome do banco configurado em MONGO_INITDB_DATABASE
    client = MongoClient('mongodb://localhost:27017/')
    db = client['meu_banco']
    collection = db['balanco_patrimonial']
    data = list(collection.find())

    liquidez_corrente = calc_liquidez_corrente(data)
    liquidez_corrente.append(1.87)
    generate_financial_analysis(liquidez_corrente, [84.58, 99.08], [80.41, 3.91], [45, 35])
    # def generate_financial_analysis( current_liquidities, gross_margins, net_margins, ebitda_margins  
    return data

def calc_liquidez_corrente(balancos):
    liquidez_corrente = []
    for balanco in balancos:
        ativo_circulante = None
        passivo_circulante = None

        # Busca nos rootNodes
        for root in balanco.get('rootNodes', []):
            # Ativo Circulante
            if root['name'] == 'Ativo':
                for child in root.get('children', []):
                    if child['name'] == 'Ativo Circulante':
                        ativo_circulante = child['value']
            # Passivo Circulante
            if root['name'] == 'Passivo':
                for child in root.get('children', []):
                    if child['name'] == 'Passivo Circulante':
                        passivo_circulante = child['value']

        # Só calcula se encontrou ambos
        if ativo_circulante is not None and passivo_circulante is not None and passivo_circulante != 0:
            liquidez = ativo_circulante / passivo_circulante
        else:
            liquidez = None  # Nenhum cálculo possível
        
        liquidez_corrente.append(liquidez)
    
    return liquidez_corrente

def generate_financial_analysis(
    current_liquidities,
    gross_margins,
    net_margins,
    ebitda_margins
):
    response: ChatResponse = chat(model='qwen2.5:7b', messages=[
        {
            'role': 'user',
            'content': f"""
                Considere que você está recebendo arrays contendo os índices de liquidez corrente, margem bruta, margem líquida e margem EBITDA da empresa ao longo de diferentes períodos. Em todos os arrays, o primeiro valor (índice 0) representa o período mais antigo, e assim sucessivamente, até o último valor (índice n-1), que é o período mais atual.

                Quero que você faça uma análise temporal detalhada dos históricos de cada um desses índices, focando nos seguintes pontos:

                1. Analise se, com base nos valores fornecidos, cada índice está adequado em cada período avaliado. Considere se há melhora ou piora com o passar do tempo, apontando tendências, riscos e oportunidades.
                2. Para qualquer quantidade de valores nos arrays, discorra sobre o comportamento dos índices e explique o que cada variação pode significar.
                3. Por fim, dê recomendações práticas sobre como a empresa pode melhorar cada índice, se necessário.

                Valores recebidos:
                Liquidez Corrente: {current_liquidities}
                Margem Bruta: {gross_margins}
                Margem Líquida: {net_margins}
                Margem EBITDA: {ebitda_margins}

                Responda em português, por favor. Além disso, seja bem detalhista no seu texto, não se preocupe em gastar tokens, quero que você seja o melhor possível
            """,
        },
    ])
    print(response['message']['content'])


fetch_balanco_patrimonial_data()

