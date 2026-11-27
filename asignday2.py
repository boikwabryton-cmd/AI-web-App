from flask import Flask, jsonify, request

app = Flask(__name__)

sheds = [
    {"name": "ICT", "date": "3/3/2021", "count": 50},
    {"name": "SMC", "date": "3/4/2021", "count": 30},
    {"name": "PRA", "date": "3/5/2021", "count": 80}
]

@app.route("/api/eggs", methods=["GET"])
def get_sheds():
    total_eggs_collected = sum(item["count"] for item in sheds)
    return jsonify({"records": sheds, "total eggs collected": total_eggs_collected}), 200

@app.route("/api/eggs", methods=["POST"])
def udated_sheds():
    data = request.get_json(silent=True)

    if not data or "name" not in data or "date" not in data or "count" not in data:
        return jsonify({"error": "shed name, date and counts are required"}),400
    try:
        egg_count = int(data['count'])
        if egg_count < 0:
            return jsonify({"error", "count must be greater that zero"}), 400
    except (TypeError, ValueError):
        return jsonify({"error", "count must be a vlid number"}), 400


    updated_shed = {
        "name": data["name"],
        "date": data["date"],
        "count": egg_count
    }
    sheds.append(updated_shed)
    total_eggs_collected = sum(item["count"] for item in sheds)
    return jsonify({"records": updated_shed, "total_eggs_colleted": total_eggs_collected})
  

if __name__ == "__main__":
  app.run(debug=True)























