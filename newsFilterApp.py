import os
from dotenv import load_dotenv

from flask import Flask, render_template, request, jsonify
from flask.cli import load_dotenv
from pymongo import MongoClient
import certifi

load_dotenv()

MONGODB_URI = os.getenv("API_KEY")
client = MongoClient(
    MONGODB_URI,
    tls=True,
    tlsCAFile=certifi.where()
)

db = client["news_db"]
collection = db["articles"]

app = Flask(__name__)

@app.route("/")
def start_index():
    return render_template("index.html")


@app.route("/welcome")
def welcome():
    return "<html><body><h1><em>Welcome to CS4800 News Search!</em></h1></body></html>"


# /search?tag=technology
@app.route("/search")
def search_articles():
    tag = request.args.get("tag")

    if not tag:
        return jsonify({"error": "Please provide a tag parameter"}), 400

    results = []
    query = {"tags": {"$regex": f"^{tag}$", "$options": "i"}}

    for article in collection.find(query):
        article["_id"] = str(article["_id"])
        results.append(article)

    return jsonify(results)


app.run(host="0.0.0.0", port=5050, debug=True)