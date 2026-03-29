from flask import Flask, request, jsonify
from flask_cors import CORS
import openai

openai.api_key = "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"

from pymongo import MongoClient
import bcrypt

client = MongoClient("mongodb+srv://sukunadevilking000_db_user:<db_password>@tech.lyyw7v8.mongodb.net/?appName=tech")
db = client["study_app"]
users = db["users"]

app = Flask(__name__)
CORS(app)



@app.route('/chat', methods=['POST'])
def chat():
    user_msg = request.json['msg']

    response = openai.ChatCompletion.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You are a helpful study assistant."},
            {"role": "user", "content": user_msg}
        ]
    )

    reply = response['choices'][0]['message']['content']

    return jsonify({"reply": reply})
    
@app.route('/signup', methods=['POST'])
def signup():
    data = request.json
    username = data['username']
    password = data['password']

    hashed = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())

    users.insert_one({
        "username": username,
        "password": hashed
    })

    return jsonify({"msg": "User created"})
    
@app.route('/login', methods=['POST'])
def login():
    data = request.json
    user = users.find_one({"username": data['username']})

    if user and bcrypt.checkpw(data['password'].encode('utf-8'), user['password']):
        return jsonify({"msg": "Login success"})
    else:
        return jsonify({"msg": "Invalid credentials"})

import os
port = int(os.environ.get("PORT", 5000))
app.run(host="0.0.0.0", port=port)
