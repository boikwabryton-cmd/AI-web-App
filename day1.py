from flask import Flask, jsonify

app = Flask(__name__)

inventory = {
    "maize flour": {"price": 2800, "stock": 120},
    "rice": {"price": 4500, "stock": 200},
    "cooking oil": {"price": 1800, "stock": 45},
}


@app.route("/api/products")
def get_products():
  return jsonify(inventory)


if __name__ == "__main__":
  app.run(debug=True)




  