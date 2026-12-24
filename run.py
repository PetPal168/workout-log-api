from workout_api import create_app

app = create_app()
print("APP_MODE =", app.config["APP_MODE"])
print("DB URL   =", app.config["SQLALCHEMY_DATABASE_URI"])

if __name__ == "__main__":
    app.run(port=5000)