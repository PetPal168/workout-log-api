from flask import jsonify

from workout_api.workouts import workouts_bp


@workouts_bp.get("/")
def list_workouts():
    # Stub: will return the logged-in user's workouts from the DB later.
    return jsonify([])
