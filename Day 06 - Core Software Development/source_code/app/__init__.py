"""UmoyaTrack application factory."""
import logging
from pathlib import Path

from flask import Flask, g, render_template

from app import db, security
from app.config import Config


def money(cents):
    """Format integer cents as R1,234.56."""
    return "R{:,.2f}".format((cents or 0) / 100)


def create_app(overrides=None):
    app = Flask(__name__)
    app.config.from_object(Config)
    if overrides:
        app.config.update(overrides)
    _setup_logging(app)

    app.teardown_appcontext(db.close_db)
    app.before_request(security.load_user)
    app.before_request(security.check_csrf)
    app.jinja_env.filters["money"] = money
    app.jinja_env.globals["csrf_token"] = security.csrf_token

    from app.web import admin, auth, driver, reports, tracking, waybills
    for module in (auth, waybills, driver, tracking, reports, admin):
        app.register_blueprint(module.bp)

    @app.context_processor
    def inject_user():
        return {"current_user": g.get("user")}

    @app.errorhandler(403)
    def forbidden(_e):
        return render_template("message.html", title="Not allowed",
                               text="You do not have access to this page."
                               ), 403

    @app.errorhandler(404)
    def missing(_e):
        return render_template("message.html", title="Not found",
                               text="That page does not exist."), 404

    @app.errorhandler(400)
    def bad(_e):
        return render_template("message.html", title="Bad request",
                               text="The form expired. Go back and try "
                               "again."), 400

    return app


def _setup_logging(app):
    path = app.config.get("LOG_FILE")
    log = logging.getLogger("umoyatrack")
    if path and not any(isinstance(h, logging.FileHandler)
                        and h.baseFilename == str(Path(path).resolve())
                        for h in log.handlers):
        Path(path).parent.mkdir(parents=True, exist_ok=True)
        handler = logging.FileHandler(path, encoding="utf-8")
        handler.setFormatter(logging.Formatter(
            "%(asctime)s %(levelname)s %(message)s"))
        log.addHandler(handler)
        log.setLevel(logging.INFO)
