
from flask import Flask, render_template, request, jsonify
from flask_cors import CORS

from services.gst_service import predict_gst
from utils.validator import validate_hsn, validate_product

app = Flask(__name__)
CORS(app)  

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    try:
        data = request.get_json()
        if not data:
            return jsonify({"error": "No JSON data received"}), 400

        hsn = data.get("hsn", "").strip()
        product = data.get("product", "").strip()

        if not hsn:
            return jsonify({"error": "HSN code is required"}), 400
        if not product:
            return jsonify({"error": "Product name is required"}), 400

        if not validate_hsn(hsn):
            return jsonify({"error": "Invalid HSN Code format"}), 400

        if not validate_product(product):
            return jsonify({"error": "Invalid product name"}), 400

        # Get prediction
        result = predict_gst(hsn, product)

        # Make sure result has expected keys
        response = {
            "hsn_code": result.get("hsn_code", hsn),
            "product_name": result.get("product_name", product),
            "domain": result.get("domain", "N/A"),
            "gst_rate": result.get("gst_rate", "N/A"),
            "reason": result.get("reason", "No reason available")
        }

        return jsonify(response)

    except Exception as e:
        return jsonify({
            "error": "Something went wrong during prediction",
            "details": str(e)
        }), 500

def run_console_mode():
    print("\n=== GST Prediction Console Mode ===")
    print("Type 'exit' to quit\n")

    while True:
        hsn = input("Enter HSN Code: ").strip()
        if hsn.lower() == "exit":
            print("Goodbye!")
            break

        product = input("Enter Product Name: ").strip()

        if not validate_hsn(hsn):
            print("❌ Invalid HSN Code\n")
            continue

        if not validate_product(product):
            print("❌ Invalid Product Name\n")
            continue

        try:
            result = predict_gst(hsn, product)

            print("\n" + "─" * 40)
            print(" GST PREDICTION RESULT ".center(40, "─"))
            print(f"HSN Code      : {result.get('hsn_code', hsn)}")
            print(f"Product Name  : {result.get('product_name', product)}")
            print(f"Domain        : {result.get('domain', 'N/A')}")
            print(f"GST Rate      : {result.get('gst_rate', 'N/A')}%")
            print("─" * 40 + "\n")

        except Exception as e:
            print(f"Error: {str(e)}\n")

if __name__ == "__main__":
    import sys

    if len(sys.argv) > 1 and sys.argv[1] == "--console":
        run_console_mode()
    else:
        print("Starting GST Prediction Web App...")
        print("Open your browser at: http://127.0.0.1:5000")
        app.run(debug=True, host="0.0.0.0", port=5000)





