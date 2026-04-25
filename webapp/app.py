from flask import Flask, jsonify
import os, socket, redis

app = Flask(__name__)
cache = redis.Redis(host=os.environ.get("REDIS_HOST", "redis"), port=6379)

@app.route("/")
def index():
    try:
        visits = cache.incr("visits")
    except Exception:
        visits = "unavailable"
    return f"<h1>GitHub Cloud Lab</h1><p>Odwiedziny: <strong>{visits}</strong></p>"
