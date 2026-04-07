from flask import Flask, jsonify, request
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address
from marshmallow import Schema, ValidationError, fields, validate

app = Flask(__name__)
app.config["JSON_SORT_KEYS"] = False

limiter = Limiter(
    key_func=get_remote_address,
    default_limits=["100 per hour", "20 per minute"],
    storage_uri="memory://",
)
limiter.init_app(app)


class ContactRequestSchema(Schema):
    name = fields.Str(
        required=True,
        validate=validate.Length(min=2, max=100),
        error_messages={"required": "The 'name' field is required."},
    )
    email = fields.Email(
        required=True,
        error_messages={"required": "The 'email' field is required."},
    )
    message = fields.Str(
        required=True,
        validate=validate.Length(min=10, max=1000),
        error_messages={"required": "The 'message' field is required."},
    )
    priority = fields.Str(
        load_default="normal",
        validate=validate.OneOf(["low", "normal", "high"]),
    )


contact_request_schema = ContactRequestSchema()


@app.errorhandler(ValidationError)
def handle_validation_error(error):
    return jsonify({"error": "Validation failed", "details": error.messages}), 400


@app.errorhandler(429)
def handle_rate_limit(error):
    return jsonify(
        {
            "error": "Rate limit exceeded",
            "details": error.description,
        }
    ), 429


@app.route("/health", methods=["GET"])
@limiter.exempt
def health_check():
    return jsonify({"status": "ok"}), 200


@app.route("/api/contact", methods=["POST"])
@limiter.limit("5 per minute")
def submit_contact():
    if not request.is_json:
        return jsonify({"error": "Request body must be JSON."}), 415

    payload = request.get_json(silent=True)
    if payload is None:
        return jsonify({"error": "Malformed JSON payload."}), 400

    validated_data = contact_request_schema.load(payload)

    return jsonify(
        {
            "message": "Contact request accepted.",
            "data": validated_data,
        }
    ), 201


if __name__ == "__main__":
    app.run(debug=True)
