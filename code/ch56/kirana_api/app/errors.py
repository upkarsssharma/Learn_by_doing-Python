from flask import jsonify


def register_errors(app):
    @app.errorhandler(404)
    def not_found(err):
        return jsonify(error="not found"), 404

    @app.errorhandler(500)
    def server_error(err):
        return jsonify(error="internal error"), 500
