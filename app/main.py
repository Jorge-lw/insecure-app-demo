from flask import Flask
from app.routes.vulns import bp as vulns_bp
# Note: For the fixed version we'll import the fixed blueprint instead

def create_app(config_name="insecure"):
    app = Flask(__name__)
    # deliberately insecure config for demo
    app.config.from_mapping(
        SECRET_KEY = "hardcoded_secret_for_demo",  # intentionally bad
        DEBUG = True,
        DATABASE = "app/demo.db"
    )

    app.register_blueprint(vulns_bp, url_prefix='/vuln')
    return app

if __name__ == "__main__":
    app = create_app()
    app.run(host="0.0.0.0", port=5000)

