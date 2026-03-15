from flask import Flask, render_template, request, jsonify
import requests
from database import save_order

app = Flask(__name__)

# Homepage
@app.route("/")
def home():
    return render_template("index.html")


# Start AI Call
@app.route("/start_call")
def start_call():

    agent_id = "fdb7a5b6-b883-40ab-ae59-48aa446b3e9b"
    phone = "+919073527887"
    api_key = "bn-b24baa86b4f24d77b160cc637b59ac09"

    url = "https://api.bolna.ai/call"

    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }

    data = {
        "agent_id": agent_id,
        "recipient_phone_number": phone
    }

    try:
        response = requests.post(url, json=data, headers=headers)

        print(response.status_code)
        print(response.text)

        return jsonify({
            "status": "call_started"
        })

    except Exception as e:

        return jsonify({
            "status": "error",
            "message": str(e)
        })


@app.route("/webhook", methods=["POST"])
def webhook():
    data = request.get_json()
    print("Webhook data received:", data)

    shop_name = data.get("shop_name")
    gift = data.get("gift")
    shop_no = data.get("shop_no")
    area = data.get("area")
    landmark = data.get("landmark")
    pincode = data.get("pincode")

    save_order(shop_name, gift, shop_no, area, landmark, pincode)

    return jsonify({"status": "saved"})


if __name__ == "__main__":
    app.run(debug=True)