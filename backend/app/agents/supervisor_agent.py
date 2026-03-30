from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_google_genai import ChatGoogleGenerativeAI

SUPERVISOR_PROMPT = """
You are a smart Personal Finance Supervisor.
Route the user query to the BEST agent:
- stock / ticker/ price/news/share -> StockAgent
-crypto / coin/bitcoin/eth/sol -> CryptoAgent
- news/ research/analysis / market / sentiment -> MarketAgent
-Otherwise answer directly or END.

Respond with ONLY: stock | crypto | research | END
"""

def create_supervisor_agent():
    prompt = ChatPromptTemplate.from_messages([("system",SUPERVISOR_PROMPT),("human","{input}")])
    chain = prompt |llm | StrOutputParser()
    return chain
