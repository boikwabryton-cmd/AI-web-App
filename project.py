from flask import Flask, jsonify, request, render_template
from flask_cors import CORS
import anthropic, os 
from dotenv import load_dotenv


load_dotenv()
app = Flask(__name__)
CORS(app)
client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))


@app.route("/")
def home():
    return render_template("index.html")



@app.route("/api/process", methods=["POST"])
def process():
    try:
        text = request.json.get("text", "")
        if not text:
            return jsonify({"error": "No text provided"}), 400

        message = client.messages.create(
            model="claude-haiku-4-5",
            max_tokens = 200,
            messages=[{"role": "user", "content": text}]
        )
        return jsonify({"result":message.content[0].text})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__== "__main__":
    PORT = int(os.environ.get("port", 5000))
    app.run(host="0.0.0.0",port=PORT)




        








