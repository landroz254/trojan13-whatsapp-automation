import os
import requests

from dotenv import load_dotenv
from flask import Blueprint, render_template, request, flash, redirect, url_for

load_dotenv()

whatsapp = Blueprint("whatsapp", __name__)

ACCESS_TOKEN = os.getenv("ACCESS_TOKEN")
PHONE_NUMBER_ID = os.getenv("PHONE_NUMBER_ID")


@whatsapp.route("/", methods=["GET", "POST"])
def send_message():

    if request.method == "POST":

        phone = request.form["phone"]
        message = request.form["message"]

        url = f"https://graph.facebook.com/v23.0/{PHONE_NUMBER_ID}/messages"

        headers = {
            "Authorization": f"Bearer {ACCESS_TOKEN}",
            "Content-Type": "application/json"
        }

        data = {
            "messaging_product": "whatsapp",
            "to": phone,
            "type": "text",
            "text": {
                "body": message
            }
        }

        response = requests.post(url, headers=headers, json=data)

        if response.status_code == 200:
            flash("Message sent successfully!")
        else:
            flash(response.text)

        return redirect(url_for("whatsapp.send_message"))

    return render_template("send.html")
