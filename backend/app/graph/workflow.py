from typing import TypedDict,Annotated
from langgraph.graph import StateGraph,END
from langgraph.graph.message import add_messages
from langchain_core.messages import HumanMessage
from langchain_google_genai import ChatGoogleGenerativeAI
import os

from backend.app.agents.crypto_agent import create_crypto_agent
from backend.app.agents.stock_agent import create_stock_agent
from backend.app.agents.supervisor_agent import create_supervisor_agent
from backend.app.agents.research_agent import create_research_agent 

class AgentState(TypedDict):
    messages:Annotated[list,add_messages]

llm  = ChatGoogleGenerativeAI( 
    model="gemini-2.5-flash",
    temperature=0.5,
    api_key=os.environ.get("GEMINI_API_KEY")
)

stock_agent = create_stock_agent(llm)
research_agent = create_research_agent(llm)
crypto_agent = create_crypto_agent(llm)
supervisor_agent = create_supervisor_agent(llm)

def supervisor_node(state:AgentState):
    result = supervisor_agent.invoke({"input": state["messages"][-1].content})
    lower=result.lower()
    if "stock" in lower:
        return {"next":"StockAgent"}
    elif "crypto" in lower:
        return {"next":"CryptoAgent"}
    elif "research" in lower:
        return {"next":"ResearchAgent"}
    return {"next":END}

def stock_node(state:AgentState):
    result = stock_agent.invoke(state)
    return {"messages":[HumanMessage(content=result["messages"][-1].content, name="StockAgent")]}

def crypto_node(state:AgentState):
    result=crypto_agent.invoke(state)
    return {"messages":[HumanMessage(content=result["messages"][-1].content, name="CryptoAgent")]}

def research_node(state:AgentState):
    result=research_agent.invoke(state)
    return {"messages":[HumanMessage(content=result["messages"][-1].content, name="ResearchAgent")]}

workflow = StateGraph(AgentState)
workflow.add_node("Supervisor", supervisor_node)
workflow.add_node("StockAgent", stock_node)
workflow.add_node("CryptoAgent", crypto_node)
workflow.add_node("ResearchAgent", research_node)

workflow.set_entry_point("Supervisor")
workflow.add_conditional_edges("Supervisor", {
    "StockAgent": lambda state: state["messages"][-1].content.lower().find("stock") != -1,
    "CryptoAgent": lambda state: state["messages"][-1].content.lower().find("crypto") != -1,
    "ResearchAgent": lambda state: state["messages"][-1].content.lower().find("research") != -1,
    END:END,
})

workflow.add_edge("StockAgent", END)
workflow.add_edge("CryptoAgent", END)
workflow.add_edge("ResearchAgent", END)

graph = workflow.compile()