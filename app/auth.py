from flask import Blueprint

auth = Blueprint("auth", __name__)


@auth.route("/login")
def login():
    return "<h1>Login Page Coming Soon</h1>"


@auth.route("/register")
def register():
    return "<h1>Register Page Coming Soon</h1>"
