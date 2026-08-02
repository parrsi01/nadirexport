"""Public website routes."""

from __future__ import annotations

from flask import Blueprint, current_app, flash, jsonify, redirect, render_template, url_for
from flask_wtf import FlaskForm
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError
from wtforms import EmailField, StringField, SubmitField, TextAreaField
from wtforms.validators import DataRequired, Email, Length, Optional

from .extensions import db

main = Blueprint("main", __name__)


class ContactForm(FlaskForm):
    """Validated contact intake form; delivery is intentionally not configured yet."""

    name = StringField("Name", validators=[DataRequired(), Length(max=120)])
    email = EmailField("Email", validators=[DataRequired(), Email(), Length(max=254)])
    company = StringField("Company", validators=[Optional(), Length(max=160)])
    message = TextAreaField(
        "How can we help?", validators=[DataRequired(), Length(min=20, max=2000)]
    )
    submit = SubmitField("Prepare enquiry")


@main.get("/")
def home():
    return render_template("home.html")


@main.get("/about")
def about():
    return render_template("about.html")


@main.get("/products")
def products():
    product_groups = [
        {
            "name": "Lumber",
            "description": (
                "A clear path to responsibly sourced timber for construction and manufacturing."
            ),
            "tone": "wood",
        },
        {
            "name": "Porcelain tile",
            "description": (
                "Material-led sourcing for durable surfaces, finishes, and architectural programs."
            ),
            "tone": "stone",
        },
        {
            "name": "Ceramic tile",
            "description": (
                "A flexible product category ready for approved specifications and market "
                "requirements."
            ),
            "tone": "clay",
        },
    ]
    return render_template("products.html", product_groups=product_groups)


@main.route("/contact", methods=["GET", "POST"])
def contact():
    form = ContactForm()
    if form.validate_on_submit():
        current_app.logger.info(
            "Contact form validated in preview mode; no data was stored or sent."
        )
        flash(
            "The enquiry form is ready for integration, but no delivery provider is "
            "configured yet.",
            "info",
        )
        return redirect(url_for("main.contact"))

    status_code = 400 if form.is_submitted() else 200
    return render_template("contact.html", form=form), status_code


@main.get("/healthz")
def healthz():
    return jsonify(status="ok")


@main.get("/readyz")
def readyz():
    try:
        db.session.execute(text("SELECT 1"))
    except SQLAlchemyError:
        db.session.rollback()
        return jsonify(status="not_ready"), 503
    return jsonify(status="ready")
