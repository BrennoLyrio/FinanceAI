import os
import certifi

from menu import menu_select

os.environ['REQUESTS_CA_BUNDLE'] = certifi.where()

from ollama import chat
from ferramentas import avaliar_empresa, detectar_comando

def run_agente(user_input: str, modelo: str = "qwen2.5:7b") -> str:

    comando, argumento = detectar_comando(user_input)

    if comando == "avaliar":
        return avaliar_empresa(argumento)

    # Qualquer outra coisa: LLM
    resposta = chat(model=modelo, messages=[
        {"role": "system", "content": (
            "Sua tarefa é classificar se a pergunta do usuário está relacionada "
            "a administração de empresas ou finanças. "
            "Caso a pergunta seja relacionada, quero que vocÊ responda **apenas** com 'É financeira' ou 'Não é financeira'. "
            "Não explique, não adicione mais nada."
        )},
        {"role": "user", "content": user_input}
    ])

    if resposta.message.content == "É financeira":
        return menu_select()
    else:
        return resposta.message.content

if __name__ == "__main__":
    print("Agente Financeiro iniciado! Digite 'sair' para encerrar")
    while True:
        entrada = input("Você: ")
        if entrada.lower() in ["sair", "exit", "quit"]:
            break
        resposta = run_agente(entrada)
        print(f"Agente: {resposta}\n")
