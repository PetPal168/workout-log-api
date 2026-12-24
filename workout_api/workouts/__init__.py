from flask import Blueprint

workouts_bp = Blueprint("workouts", __name__, url_prefix="/workouts")

from workout_api.workouts import routes  # noqa: E402, F401