from flask import Flask, request
import requests

app = Flask(__name__)

PAGE_TOKEN = "EAAZCgcQJiYVsBTe1ORrkuiGbY4HA87JR0MFrB0PnFNmsmWxJzlAUl7kqc7ZBAxjWixeOBUGvH5xY1blnH02Ao7ooDyy37MgYc1oy8tDZBv74P6i4sdNI2Y9DT66LRQP0uALfwnB4p9XoYRTLsgKrZCSheEYDhtQwDSmL8XabZAbtkChcjzSF8Ta2ASc9MW9eZAMPeikPMl7E1hi7hT9oMwAs3hgf5WPieAdW6dlNmQkt2HLbyNSQfiWAZDZD"
VERIFY_TOKEN = "tapdoan_ae_cay_lap_4"

@app.route('/webhook', methods=['GET'])
def verify():
    if request.args.get('hub.verify_token') == VERIFY_TOKEN:
        return request.args.get('hub.challenge')
    return 'Sai token', 403

@app.route('/webhook', methods=['POST'])
def webhook():
    data = request.get_json()
    for entry in data.get('entry', []):
        for msg in entry.get('messaging', []):
            sender = msg['sender']['id']
            if 'message' in msg:
                text = msg['message'].get('text','')
                send_message(sender, f"Tập đoàn ae đã nhận: {text}")
    return 'ok', 200

def send_message(recipient, text):
    url = f"https://graph.facebook.com/v19.0/me/messages?access_token={PAGE_TOKEN}"
    requests.post(url, json={"recipient":{"id":recipient},"message":{"text":text}})

if __name__ == '__main__':
    app.run()