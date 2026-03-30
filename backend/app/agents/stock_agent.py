from langchain_core.tools import tool
from langgraph.prebuilt import create_react_agent
from langchain_google_genai import ChatGoogleGenerativeAI
import yfinance as yf

@tool
def get_stock_price(symbol:str)->str:
    """Get the latest stock price for any ticker (AAPL, TSLA ,etc.)"""
    try:
        ticker=yf.Ticker(symbol.upper())
        price=ticker.info.get("currentPrice") or ticker.info.get("regularMarketPrice")
        return f"The current price of {symbol.upper()} is ${price:.2f} " if price else f"Could not retrieve the price for {symbol.upper()}."

    except Exception as e:
        return f" Error fetching {symbol.upper()} price: {str(e)}"    

@tool
def get_stock_info(symbol:str)->str:
    """Get the latest stock information including market cap,PE, volume."""
    try:
        info=yf.Ticker(symbol.upper()).info
        return (
            f"{symbol.upper()} Stock Information:\n"
            f"Market Cap: ${info.get('marketCap', 'N/A'):,}\n"
            f"P/E Ratio: {info.get('trailingPE', 'N/A')}\n"
            f"Volume: {info.get('volume', 'N/A'):,}"
        )

    except Exception as e:
        return f"Error fetching {symbol.upper()} information: {str(e)}"

def create_stock_agent():
    return create_react_agent(llm,[get_stock_price,get_stock_info],agent_name="StockAgent")    