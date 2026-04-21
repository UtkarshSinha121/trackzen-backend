from app import create_app
from app.extensions import mongo

app = create_app()

@app.route("/")
def home():
    mongo.db.test.insert_one({"app": "TrackZen Working"})
    return "🚀 TrackZen API is running!"


if __name__ == "__main__":
    app.run(debug=True)