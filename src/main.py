import os 
import redis
from flask import Flask
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
cache = redis.Redis(
    host=os.getenv("REDIS_HOST", "redis"),
    port=int(os.getenv("REDIS_PORT", 6379)),
)

@app.route("/")
def hello():
    count = cache.incr("hits")
    return f"Hello from docker! I have been seen {count} time(s). \n"

if __name__== "__main__":
    app.run(host="0.0.0.0", port=5000)
