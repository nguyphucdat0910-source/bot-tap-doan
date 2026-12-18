import os
from flask import Flask, request
import requests
TOKEN="9239653701:AAGPJNuUJPZ9Urajxc-A3JDc0jzl1IDBTj4"
app=Flask(__name__)
@app.route('/')
def home(): return 'Bot tap doan is running!'
@app.route('/webhook',methods=['POST'])
def webhook():
 data=request.json
 if "message" in data:
  chat_id=data["message"]["chat"]["id"]
  text=data["message"].get("text","")
  requests.post(f"https://api.telegram.org/bot{TOKEN}/sendMessage",json={"chat_id":chat_id,"text":f"Nhận: {text}"})
 return "ok"
if __name__=='__main__': app.run(host='0.0.0.0',port=int(os.environ.get('PORT',10000)))
