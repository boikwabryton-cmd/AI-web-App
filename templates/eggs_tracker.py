from flask import Flask, jsonify, request, render_template
import re

app = Flask(__name__)

shed_records = [
    {"name": "A", "date": "01/03/2021", "count": 23},
    {"name": "B", "date": "02/02/2029", "count": 33},
]



@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/eggs", methods=["GET"])

def get_sheds():
    total_eggs_collected = sum(item["count"] for item in shed_records)
    
    return jsonify({
        "records": shed_records,
        "total_eggs_collected": total_eggs_collected,
    })


@app.route("/api/eggs", methods=["POST"])
def add_shed():
    data = request.get_json(silent=True) or {}

    name = data.get("name")
    date = data.get("date")
    count = data.get("count")

    
    if not isinstance(name, str) or not any(ch.isalpha() for ch in name.strip()):
        return jsonify({"error": "enter a valid shed name"}), 400

    
    if isinstance(count, bool) or not isinstance(count, int):
        return jsonify({"error": "enter a number"}), 400

    
    if not isinstance(date, str) or not re.fullmatch(r"\d{2}/\d{2}/\d{4}|\d{4}-\d{2}-\d{2}", date.strip()):
        return jsonify({"error": "enter date of the egg collection"}), 400

    if count < 0:
        return jsonify({"error": "enter a number greater than zero"}), 400

    records = {"name": name.strip(), "date": date.strip(), "count": count}

    shed_records.append(records)
    total_eggs_collected = sum(item["count"] for item in shed_records)

    
    return jsonify({
        "record": records,
        "records": shed_records,
        "total_eggs_collected": total_eggs_collected,
    }), 201


if __name__ == "__main__":
    app.run(debug=True)