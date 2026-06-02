from fastapi import FastAPI, Request
import requests

app = FastAPI()

WEBHOOK_URL = ""

@app.post("/webhook")
async def webhook(request: Request):
    data = await request.json()
    
    # Lark verification
    if 'challenge' in data:
        return {'challenge': data['challenge']}
    
    # Get message content
    try:
        msg = data['event']['message']['content']
    except:
        return {'code': 0}
    
    # Forward to group chat
    requests.post(WEBHOOK_URL, json={
        "msg_type": "text",
        "content": {"text": msg}
    })
    
    return {'code': 0}
