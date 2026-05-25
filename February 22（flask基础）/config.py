from flask import Flask


class DefaultConfig:
    SECRET_KEY = 'hhh'


app = Flask(__name__)

app.config.from_object(DefaultConfig)
