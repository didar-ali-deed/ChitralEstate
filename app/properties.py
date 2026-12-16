from decimal import Decimal, InvalidOperation
from flask import Blueprint, abort, flash, redirect, render_template, request, url_for
from flask_login import current_user, login_required
from sqlalchemy import or_
from app import db
from app.models import Property

properties_bp = Blueprint("properties", __name__)

def _property_data(form):
    title = form.get("title", "").strip()
    description = form.get("description", "").strip()
    address = form.get("address", "").strip()
    city = form.get("city", "Chitral").strip()
    kind = form.get("property_type", "House").strip()
    image_url = form.get("image_url", "").strip()
    try:
        price = Decimal(form.get("price", "0"))
        bedrooms = int(form.get("bedrooms", 0))
        bathrooms = int(form.get("bathrooms", 0))
        area = int(form.get("area_sqft", 0))
    except (InvalidOperation, ValueError):
        raise ValueError("Price and property dimensions must be valid numbers.")
    if not title or len(title) > 120 or not description or not address:
        raise ValueError("Title, description and address are required.")
    if price <= 0 or min(bedrooms, bathrooms, area) < 0:
        raise ValueError("Price must be positive and dimensions cannot be negative.")
    if kind not in {"House", "Apartment", "Land", "Commercial"}:
        raise ValueError("Choose a valid property type.")
    if image_url and not image_url.startswith(("https://", "http://")):
        raise ValueError("Image URL must start with http:// or https://.")
    return dict(title=title, description=description, address=address, city=city or "Chitral",
                property_type=kind, image_url=image_url or None, price=price,
                bedrooms=bedrooms, bathrooms=bathrooms, area_sqft=area)

@properties_bp.get("/")
def home():
    query = Property.query.filter_by(status="Available")
    term = request.args.get("q", "").strip()
    city = request.args.get("city", "").strip()
    kind = request.args.get("type", "").strip()
    minimum = request.args.get("min_price", "").strip()
    maximum = request.args.get("max_price", "").strip()
    if term:
        query = query.filter(or_(Property.title.ilike(f"%{term}%"),
                                 Property.description.ilike(f"%{term}%"),
                                 Property.address.ilike(f"%{term}%"),
                                 Property.city.ilike(f"%{term}%")))
    if city:
        query = query.filter(Property.city.ilike(f"%{city}%"))
    if kind in {"House", "Apartment", "Land", "Commercial"}:
        query = query.filter_by(property_type=kind)
    try:
        if minimum: query = query.filter(Property.price >= Decimal(minimum))
        if maximum: query = query.filter(Property.price <= Decimal(maximum))
    except InvalidOperation:
        flash("Price filters must be valid numbers.", "error")
    listings = query.order_by(Property.created_at.desc()).paginate(
        page=request.args.get("page", 1, type=int), per_page=9, error_out=False)
    return render_template("properties/home.html", listings=listings)

@properties_bp.get("/property/<int:property_id>")
def detail(property_id):
    listing = db.get_or_404(Property, property_id)
    return render_template("properties/detail.html", listing=listing)

@properties_bp.route("/property/new", methods=["GET", "POST"])
@login_required
def create():
    if request.method == "POST":
        try:
            listing = Property(**_property_data(request.form), user_id=current_user.id)
            db.session.add(listing)
            db.session.commit()
            flash("Your property has been published.", "success")
            return redirect(url_for("properties.detail", property_id=listing.id))
        except ValueError as exc:
            flash(str(exc), "error")
    return render_template("properties/form.html", listing=None)

@properties_bp.route("/property/<int:property_id>/edit", methods=["GET", "POST"])
@login_required
def edit(property_id):
    listing = db.get_or_404(Property, property_id)
    if listing.user_id != current_user.id:
        abort(403)
    if request.method == "POST":
        try:
            for key, value in _property_data(request.form).items():
                setattr(listing, key, value)
            db.session.commit()
            flash("Property details updated.", "success")
            return redirect(url_for("properties.detail", property_id=listing.id))
        except ValueError as exc:
            flash(str(exc), "error")
    return render_template("properties/form.html", listing=listing)

@properties_bp.post("/property/<int:property_id>/delete")
@login_required
def delete(property_id):
    listing = db.get_or_404(Property, property_id)
    if listing.user_id != current_user.id:
        abort(403)
    db.session.delete(listing)
    db.session.commit()
    flash("Property removed.", "success")
    return redirect(url_for("properties.profile"))

@properties_bp.post("/property/<int:property_id>/favorite")
@login_required
def favorite(property_id):
    listing = db.get_or_404(Property, property_id)
    if listing in current_user.saved_properties:
        current_user.saved_properties.remove(listing)
        flash("Property removed from saved listings.", "success")
    else:
        current_user.saved_properties.append(listing)
        flash("Property saved.", "success")
    db.session.commit()
    return redirect(request.referrer or url_for("properties.detail", property_id=property_id))

@properties_bp.get("/profile")
@login_required
def profile():
    mine = Property.query.filter_by(user_id=current_user.id).order_by(Property.created_at.desc()).all()
    saved = current_user.saved_properties.order_by(Property.created_at.desc()).all()
    return render_template("properties/profile.html", mine=mine, saved=saved)

@properties_bp.get("/about")
def about():
    return render_template("about.html")
