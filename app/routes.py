from flask import Blueprint, render_template

from .controllers import end, leaderboard, start


main_bp = Blueprint("main", __name__)


@main_bp.route("/")
def index():
    return render_template("index.html")


@main_bp.route("/rank", methods=["POST"])
def rank():
    return leaderboard()


@main_bp.route("/start_game", methods=["POST"])
def start_game():
    return start()


@main_bp.route("/end_game", methods=["POST"])
def end_game():
    return end()
