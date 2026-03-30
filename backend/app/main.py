from fastapi import FastAPI,Request
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse,StreamingResponse
from dotenv import load_dotenv
import os
import json
from langchain_core.messages import HumanMessage
from .graph.workflow import graph

load_dotenv()

app=FastAPI(title="Real-Time Personal Finance Assistant")

app.mount("/static",StaticFiles(directory="static"),name="static")

@app.get("/",response_class=HTMLResponse)
async def root():
    with open("static/index.html",'r') as f:
        return f.read()

@app.post("/api/chat")
async def chat(request:Request):
    data = await request.json()
    user_message = data["message"]

    async def event_stream():
        inputs={"messages":[HumanMessage(content=user_message)]}  
        for event in graph.stream(inputs,stream_mode="values"):
            if "messages" in event and event["messages"]:
                msg = event["messages"][-1].content
                yield f"data:{json.dumps({'content':msg})}\n\n"

    return StreamingResponse(event_stream(), media_type="text/event-stream")
            

