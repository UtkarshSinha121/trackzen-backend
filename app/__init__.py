from flask import Flask
from .extensions import mongo, jwt, cors
from config.config import Config

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    mongo.init_app(app)
    jwt.init_app(app)
    cors.init_app(app)
    
    
    return app