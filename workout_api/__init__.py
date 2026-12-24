from flask import Flask
from flask_migrate import Migrate
from flask_sqlalchemy import SQLAlchemy

from workout_api.config import config_by_name

db = SQLAlchemy()
migrate = Migrate()

def create_app(config_name="development"):
    app = Flask(__name__)
    app.config.from_object(config_by_name[config_name])

    db.init_app(app)
    migrate.init_app(app, db)

    from workout_api.workouts import workouts_bp
    app.register_blueprint(workouts_bp)
    return app