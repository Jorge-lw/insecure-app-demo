from flask import Blueprint, request, jsonify, render_template_string

bp = Blueprint('vulns', __name__)

# SQL injection-like (demo only - not real DB)
@bp.route('/sqli', methods=['GET'])
def sqli():
    user = request.args.get('user', '')
    # In a real app this would be a query string built unsafely
    # Here we just echo the 'vulnerable' use for demo & scanning
    return jsonify({"query": f"SELECT * FROM users WHERE name = '{user}';"})

# Reflected XSS
@bp.route('/xss', methods=['GET'])
def xss():
    name = request.args.get('name', '<script>alert(1)</script>')
    # Intentionally render unsanitized content
    return render_template_string(f"<h1>Hello {name}</h1>")

# Secrets leak endpoint
@bp.route('/secret', methods=['GET'])
def secret():
    # Demonstrates an endpoint that returns internal config (unsafe)
    return jsonify({"secret": "hardcoded_secret_for_demo"})
