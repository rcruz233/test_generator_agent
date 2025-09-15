# Gerador automático de testes Pytest (LangChain + Gemini)

## Descrição do projeto

Este projeto fornece um **agente que recebe um arquivo Python (.py)** e gera automaticamente um arquivo de testes no formato **pytest** (`test_<nome>.py`). O agente usa **LangChain** com o adaptador para **Gemini (Google GenAI)** para analisar o código e escrever testes — incluindo pelo menos um caso de sucesso e um de falha para cada função detectada.

---

### Dependências

```bash
pip install -U langchain-google-genai google-genai python-dotenv
```

## Passo a passo: rodando localmente (CLI)

1. Clone ou copie este repositório para sua máquina.
2. Crie e ative um virtualenv (opcional, recomendado):

```bash
python -m venv .venv
source .venv/bin/activate   # macOS / Linux
.\.venv\Scripts\activate  # Windows (PowerShell/CMD)
```

3. Instale as dependências:

```bash
pip install -r requirements.txt
# ou
pip install -U langchain-google-genai google-genai python-dotenv
```

4. Crie o arquivo `.env` com sua chave (`GOOGLE_API_KEY`).

5. Execute o script substituindo o nome do seu arquivo na última linha passando o arquivo `.py` de entrada:

```bash
python agent.py caminho/para/seu_arquivo.py
```
Obs: Este projeto contém um módulo de exemplo (juros_compostos.py) para teste. Basta executar:
```bash
python agent.py juros_compostos.py
```

6. Saída: um arquivo `test_seu_arquivo.py` será criado na mesma pasta do arquivo de entrada.

7. Rode os testes gerados (opcional):

```bash
pip install pytest
pytest -q test_seu_arquivo.py
```
