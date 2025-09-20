from flask import Flask, request, jsonify
import requests
import user_agent

app = Flask(__name__)

BASE_URL = "https://chatgptfree.ai/wp-admin/admin-ajax.php"
WP_NONCE = "bec617099e"  #شوف ازامل عادا بعد المراة راح كيتبدل 

@app.route("/ask", methods=["GET"])
def ask_bot():
    question = request.args.get("q", "")
    version = request.args.get("n", "chat").lower()

    if not question:
        return jsonify({"error": "Please provide a question using ?q="}), 400


    if version == "deep":
        bot_id = "4008"
        chatbot_identity = "custom_bot_4008"
    elif version == "gemini":
        bot_id = "4007"
        chatbot_identity = "custom_bot_4007"
    else:  # ChatGPT
        bot_id = "10420"
        chatbot_identity = "custom_bot_10420"

    with requests.Session() as session:
        session.get("https://chatgptfree.ai/")

        payload = {
            "_wpnonce": WP_NONCE,
            "post_id": "6",
            "url": "https://chatgptfree.ai",
            "action": "wpaicg_chat_shortcode_message",
            "message": question,
            "bot_id": bot_id,
            "chatbot_identity": chatbot_identity,
            "wpaicg_chat_history": "[]",
            "wpaicg_chat_client_id": ""
        }

        headers = {
            "User-Agent": user_agent.generate_user_agent(),
            "origin": "https://chatgptfree.ai",
            "referer": "https://chatgptfree.ai/"
        }

        response = session.post(BASE_URL, data=payload, headers=headers)

        try:
            data = response.json().get("data", "")
        except:
            data = "Error parsing response"

    return jsonify({"response": data, "version": version})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)