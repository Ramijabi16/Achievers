from flask import Flask, request, jsonify
from flask_cors import CORS
import random
import datetime

app = Flask(__name__)
CORS(app)

def generate_brand(data):
    business = data.get("business")
    audience = data.get("audience")
    style = data.get("style")

    slogans = [
        f"{business} - Crafted for {audience}",
        f"Empowering {audience} with innovation",
        f"{business}: Designed with {style} excellence",
        f"Where {style} meets purpose"
    ]

    color_palettes = [
        ["#000000", "#FFFFFF"],
        ["#1E3A8A", "#FACC15"],
        ["#7C3AED", "#F472B6"],
        ["#0F172A", "#38BDF8"]
    ]

    return {
        "business": business,
        "slogan": random.choice(slogans),
        "colors": random.choice(color_palettes),
        "marketing": f"{business} provides premium solutions tailored for {audience}. Our {style} branding approach ensures strong market presence and professional identity.",
        "generated_at": str(datetime.datetime.now())
    }

@app.route("/generate", methods=["POST"])
def generate():
    data = request.json
    result = generate_brand(data)
    return jsonify(result)

if __name__ == "__main__":
    app.run(debug=True)
