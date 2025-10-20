from flask import Flask
from app.routes.vulns import bp as vulns_bp

def create_app():
    app = Flask(__name__)
    app.config.from_mapping(
        SECRET_KEY = "hardcoded_secret_for_demo",  # intentional secret
        DEBUG = True
    )
    app.register_blueprint(vulns_bp, url_prefix='/vuln')
    return app

if __name__ == "__main__":
    app = create_app()
    app.run(host="0.0.0.0", port=5000)
