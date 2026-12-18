import os
from flask import Flask, request
import requests
app=Flask(__name__)
PAGE_TOKEN=os.environ.get("PAGE_TOKEN")
VERIFY_TOKEN="tapdoan123"
@app.route('/')
def home(): return 'Bot tap doan Messenger running!'
@app.route('/webhook',methods=['GET'])
def verify():
 if request.args.get("hub.verify_token")==VERIFY_TOKEN: return request.args.get("hub.challenge")
 return "fail",403
@app.route('/webhook',methods=['POST'])
def webhook():
 data=request.json
 for entry in data.get("entry",[]):
  for ev in entry.get("messaging",[]):
   if "message" in ev and "text" in ev["message"]:
    uid=ev["sender"]["id"]; txt=ev["message"]["text"]
    requests.post(f"https://graph.facebook.com/v18.0/me/messages?access_token={PAGE_TOKEN}",json={"recipient":{"id":uid},"message":{"text":f"Tap doan nhan: {txt}"}})
 return "ok"
if __name__=="__main__": app.run(host="0.0.0.0",port=10000)
