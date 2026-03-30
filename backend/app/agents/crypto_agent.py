from langchain_core.tools import tool
from langgraph.prebuilt import create_react_agent
from langchain_google_genai import ChatGoogleGenerativeAI
import requests

@tool
def crypto_price_tool(coin_id:str)->str:
    """Get current cryptocurrency price . Use coin_id like 'bitcoin','ethereum' etc."""
    try:
        url=f"https://api.coingecko.com/api/v3/simple/price?ids={coin_id.lower()}&vs_currencies=usd"

        data=requests.get(url).json()
        price=data.get(coin_id.lower(),{}).get('usd')
        if price is not None:
            return f"The current price of {coin_id} is ${price:.2f}."
        else:
            return f"Price data for {coin_id} not found."
    except Exception as e:
        return f"Error fetching price for {coin_id}: {str(e)}"

@tool
def get_crypto_markets_data(coin_id:str)->str:
    """Get 24h chamge, market cap, volume for any cryptocurrency. Use coin_id like 'bitcoin','ethereum' etc.""" 
    try:
        url=f"https://api.coingecko.com/api/v3/coins/{coin_id.lower()}/market_chart?vs_currency=usd&days=1"
        data=requests.get(url).json()
        current = data['prices'][-1][1]
        previous=data['prices'][0][1]
        change = ((current - previous) / previous) * 100
        return f"The current price of {coin_id} is ${current:.2f}, which is a {change:.2f}% change in the last 24 hours."
    except Exception as e:
        return f"Error fetching price for {coin_id}: {str(e)}"
    
def create_crypto_agent():
    return create_react_agent(llm,[get_crypto_markets_data,crypto_price_tool],verbose=True)    