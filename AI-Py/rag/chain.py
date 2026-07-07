import os 
from dotenv import load_dotenv, find_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.prompts import PromptTemplate

load_dotenv(find_dotenv(usecwd=True))

class ChainAdapter:
    def __init__(self, chain):
        self.chain = chain

    def run(self, texto: str) -> str:
        resposta = self.chain.invoke({"texto": texto})
        return resposta.content

def criar_chain():
    llm = ChatGoogleGenerativeAI(
        model="gemini-1.5-flash",
        temperature=0.3, 
        google_api_key=os.getenv("GOOGLE_API_KEY")
    )

    template = """
    Você é um corretor oficial da redação do ENEM. 
    Analise a redação abaixo e atribua notas de 0 a 200 para cada uma das 5 competências do ENEM.
    No final, dê uma nota geral e comentários de melhoria estruturados.

    Redação:
    {texto}

    Retorne a resposta estritamente no seguinte formato JSON:
    {{
        "competencia_1": nota,
        "competencia_2": nota,
        "competencia_3": nota,
        "competencia_4": nota,
        "competencia_5": nota,
        "nota_total": nota_soma,
        "comentarios": "seu feedback aqui"
    }}
    """

    prompt = PromptTemplate.from_template(template)
    chain = prompt | llm
    
    return ChainAdapter(chain)