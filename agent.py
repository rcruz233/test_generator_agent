import os
import sys
from pathlib import Path
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate

load_dotenv()

# Carregar as variáveis de ambiente do arquivo .env
GEMINI_API_KEY = os.getenv("GOOGLE_API_KEY")

llm = ChatGoogleGenerativeAI(model="gemini-1.5-flash")
prompt = ChatPromptTemplate.from_messages([
    ("system",
     "Você é uma IA especialista em Python e Pytest."
     "Dado um arquivo Python com funções, gere um arquivo de testes Pytest."
     "Regras: \n"
     "- O arquivo de saída deve começar com 'import pytest'.\n"
     "- O arquivo de saída deve importar as funções de {arquivo} (sem .py).\n"
     "Exemplo: from {arquivo} import minha_funcao"
     "- Crie funções 'def test_*' para cada função detectada.\n"
     "- Não use blocos markdown (sem ```python).\n"
     "- Inclua pelo menos um caso de sucesso e um de falha.\n"),
    ("human", "Código de entrada:\n\n{code}\n\nGere o arquivo de testes.")
])

def gerar_testes(caminho_arquivo: str):
    """Recebe o caminho de um arquivo .py e gera um arquivo de testes Pytest."""
    caminho = Path(caminho_arquivo)

    if not caminho.exists() or caminho.suffix != ".py":
        raise ValueError("Forneça um arquivo Python válido (.py)")

    codigo = caminho.read_text(encoding="utf-8")
    chain = prompt | llm

    resposta = chain.invoke({"code": codigo, "arquivo": caminho.stem})
    nome_saida = caminho.parent / f"test_{caminho.stem}.py"
    nome_saida.write_text(resposta.content, encoding="utf-8")

    print(f"Arquivo de testes gerado em: {nome_saida}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Passe um arquivo .py como argumento. Ex: python agent.py <arquivo_para_teste.py>")
    else:
        gerar_testes(sys.argv[1])
