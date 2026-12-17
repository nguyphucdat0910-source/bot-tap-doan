import os
from flask import Flask, request
import requests
TOKEN="EAAZCgcQJiYVsBTe1ORrkuiGbY4HA87JR0MFrB0PnFNmsmWxJzlAUl7kqc7ZBAxjWixeOBUGvH5xY1blnH02Ao7ooDyy37MgYc1oy8tDZBv74P6i4sdNI2Y9DT66LRQP0uALfwnB4p9XoYRTLsgKrZCSheEYDhtQwDSmL8XabZAbtkChcjzSF8Ta2ASc9MW9eZAMPeikPMl7E1hi7hT9oMwAs3hgf5WPieAdW6dlNmQkt2HLbyNSQfiWAZDZD"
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
