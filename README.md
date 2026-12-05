# Agente de busca com LangChain

Este projeto faz parte do nosso aprendizado sobre agentes de IA com LangChain. Montamos um agente simples de linha de comando para entender como um modelo usa uma ferramenta externa e incorpora os resultados à resposta.

## Como funciona

1. Você digita no terminal o assunto que quer pesquisar.
2. O agente usa o `gpt-5.4-mini` para formular consultas e chamar a ferramenta de busca do DuckDuckGo.
3. O modelo recebe os resultados e escreve um resumo em português com links para as fontes consultadas.

No código, podemos explorar como escrevemos as instruções do agente, como ele chama a ferramenta de busca e como o modelo usa os resultados.

## Executar localmente

Com Python 3.11 ou superior, crie o ambiente virtual e instale as dependências.

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
cp -n .env.example .env
```

Preencha `OPENAI_API_KEY` no arquivo `.env` e rode o comando abaixo.

```bash
.venv/bin/python main.py
```

Quando o programa pedir um assunto, experimente digitar `Recife Pernambuco`.

O Git ignora o arquivo `.env`, o ambiente virtual e os caches do Python. O arquivo `.env.example` pode ser versionado e contém apenas o campo vazio para a chave.
