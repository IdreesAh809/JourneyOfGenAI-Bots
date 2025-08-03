from flask import Blueprint, request, render_template
from .chatbot import get_bot_response

main = Blueprint('main', __name__)

@main.route("/", methods=["GET", "POST"])
def index():
    user_input = None
    bot_response = None
    if request.method == "POST":
        user_input = request.form.get("user_input")
        if user_input:
            bot_response = get_bot_response(user_input)
    return render_template("index.html", user_input=user_input, bot_response=bot_response)
