from langchain_core.tools import tool
from langgraph.prebuilt import create_react_agent
from langchain_google_genai import ChatGoogleGenerativeAI
from duckduckgo_search import DDGS

@tool
def market_research(query: str)->str:
    """Search real-time market news, analysis, sentiment, for stocks, crypto, commodities, etc."""
    try:
        with DDGS() as ddgs:
            results =[f".{r['title']}: {r['body'][:200]}..." for r in ddgs.text(query,max_results=5)]
        return "\n\n".join(results) or "No recent results found."
    except Exception as e:
        return f"Error during market research: {str(e)}"   

def create_research_agent():
    return create_react_agent(llm, tools=[market_research],name="Research Agent",verbose=True)     