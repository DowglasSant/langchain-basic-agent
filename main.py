import os
import sys
from pathlib import Path

from ddgs.exceptions import DDGSException
from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain_community.tools import DuckDuckGoSearchResults
from langchain_community.utilities import DuckDuckGoSearchAPIWrapper
from langchain_openai import ChatOpenAI
from openai import APIError


def create_research_agent():
    search = DuckDuckGoSearchResults(
        api_wrapper=DuckDuckGoSearchAPIWrapper(
            backend="auto",
            region="br-pt",
            max_results=5,
        ),
        max_results=5,
        output_format="json",
    )
    return create_agent(
        model=ChatOpenAI(model="gpt-5.4-mini", timeout=60, max_retries=2),
        tools=[search],
        system_prompt=(
            "Você é um especialista em pesquisa na web. "
            "Use a ferramenta de busca para pesquisar o assunto solicitado. "
            "Responda em português com um resumo abrangente, objetivo e confiável. "
            "Inclua links para as fontes usadas. Se os resultados forem "
            "insuficientes, diga isso e evite inventar informações."
        ),
    )


def main() -> int:
    load_dotenv(Path(__file__).with_name(".env"))
    if not os.getenv("OPENAI_API_KEY", "").strip():
        print("Defina OPENAI_API_KEY no arquivo .env ou no ambiente.", file=sys.stderr)
        return 1

    try:
        query = input("Sobre o que deseja pesquisar? ").strip()
    except EOFError:
        query = ""
    if not query:
        print("Informe um assunto para pesquisar.", file=sys.stderr)
        return 1

    try:
        response = create_research_agent().invoke({
            "messages": [{"role": "user", "content": query}],
        })
    except APIError as error:
        status = getattr(error, "status_code", None)
        detail = f"HTTP {status}" if status else type(error).__name__
        print(f"Falha na API da OpenAI ({detail}).", file=sys.stderr)
        return 1
    except DDGSException:
        print("A busca na web falhou. Tente novamente.", file=sys.stderr)
        return 1

    print("\nResposta do agente:\n")
    print(response["messages"][-1].text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
