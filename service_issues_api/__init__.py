from flask import Flask
from .extensions import db, migrate
from .config import config_by_name

def create_app(config_name="development"):
    app = Flask(__name__)

    app.config.from_object(config_by_name[config_name])

    print("Using config", config_by_name[config_name])
    print("Database URI:", app.config['SQLALCHEMY_DATABASE_URI'])

    db.init_app(app)
    migrate.init_app(app, db)

    from .routes import main_bp
    app.register_blueprint(main_bp)

    return app