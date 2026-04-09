from flask import Blueprint, request, jsonify, session
from models import mysql
import bcrypt

auth = Blueprint("auth", __name__)

# REGISTER

@auth.route("/register", methods = ["POST"])
def register():
    data = request.get_json()

    name = data['name']
    email = data['email']
    password = bcrypt.hashpw(data['password'].encode(),bcrypt.gensalt())
    role = data['role'] #seeker / recruiter


    cur = mysql.connection.cursor()
    cur.execute("INSERT INTO users (name, email, password, role) VALUES (%s, %s, %s, %s)", (name, email, password, role))
    mysql.connection.commit()
    cur.close()

    return jsonify({"message" : "User Registered"})

# LOGIN

@auth.route("/login", methods = ["POST"])
def login():
    data = request.get_json()

    cur = mysql.connection.cursor()
    cur.execute("SELECT * FROM users WHERE email = %s", (data['email'], ))
    user = cur.fetchone()
    cur.close()


    if user and bcrypt.checkpw(data['password'].encode(), user[3].encode()):
        session['user_id'] = user[0]
        session['role'] = user[4]

        return jsonify({"message" : "Login Successful"})

    return jsonify({"message" : "Invalid Credentials"}), 401


# LOGOUT

@auth.route("/logout")
def logout():
    session.clear()
    return jsonify({"message" : "Logged out"})


