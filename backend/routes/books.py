from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from extensions import db
from models.book import Book
from models.user import User
from datetime import datetime

books_bp = Blueprint("books", __name__)


def is_admin(user_id):
    user = User.query.get(int(user_id))
    return user and user.is_admin


def validate_rating(rating):
    """Validate rating is between 0 and 5"""
    try:
        r = float(rating)
        if r < 0 or r > 5:
            return "Rating must be between 0 and 5"
    except (TypeError, ValueError):
        return "Rating must be a valid number"
    return None


def validate_year(year):
    """Validate year is not a future date"""
    try:
        y = int(year)
        current_year = datetime.now().year
        if y > current_year:
            return f"Year cannot be in the future (current year: {current_year})"
    except (TypeError, ValueError):
        return "Year must be a valid number"
    return None


# ─── GET ALL BOOKS (with search, filter, pagination) ─────────
@books_bp.route("/", methods=["GET"])
def get_books():
    page     = request.args.get("page", 1, type=int)
    per_page = request.args.get("per_page", 20, type=int)
    search   = request.args.get("search", "", type=str)
    genre    = request.args.get("genre", "", type=str)
    sort_by  = request.args.get("sort_by", "title", type=str)

    query = Book.query

    if search:
        query = query.filter(
            db.or_(
                Book.title.ilike(f"%{search}%"),
                Book.author.ilike(f"%{search}%")
            )
        )

    if genre:
        query = query.filter(Book.genre.ilike(f"%{genre}%"))

    sort_map = {
        "title":  Book.title,
        "author": Book.author,
        "rating": Book.rating.desc(),
        "year":   Book.year.desc(),
    }
    query = query.order_by(sort_map.get(sort_by, Book.title))

    paginated = query.paginate(page=page, per_page=per_page, error_out=False)

    return jsonify({
        "books":       [b.to_dict() for b in paginated.items],
        "total":       paginated.total,
        "pages":       paginated.pages,
        "current_page": page,
        "per_page":    per_page
    }), 200


# ─── GET SINGLE BOOK ─────────────────────────────────────────
@books_bp.route("/<int:book_id>", methods=["GET"])
def get_book(book_id):
    book = Book.query.get_or_404(book_id)
    return jsonify({"book": book.to_dict()}), 200


# ─── GET ALL GENRES ──────────────────────────────────────────
@books_bp.route("/genres", methods=["GET"])
def get_genres():
    genres = db.session.query(Book.genre).distinct().order_by(Book.genre).all()
    return jsonify({"genres": [g[0] for g in genres]}), 200


# ─── ADD BOOK (Admin only) ───────────────────────────────────
@books_bp.route("/", methods=["POST"])
@jwt_required()
def add_book():
    user_id = get_jwt_identity()
    if not is_admin(user_id):
        return jsonify({"error": "Admin access required"}), 403

    data = request.get_json()
    required = ["title", "author", "genre", "description"]
    for field in required:
        if not data.get(field):
            return jsonify({"error": f"{field} is required"}), 400

    # Validate rating if provided
    if data.get("rating") is not None:
        rating_error = validate_rating(data.get("rating"))
        if rating_error:
            return jsonify({"error": rating_error}), 400

    # Validate year if provided
    if data.get("year") is not None:
        year_error = validate_year(data.get("year"))
        if year_error:
            return jsonify({"error": year_error}), 400

    book = Book(
        title       = data["title"],
        author      = data["author"],
        genre       = data["genre"],
        description = data["description"],
        cover_url   = data.get("cover_url", ""),
        read_url    = data.get("read_url", ""),
        rating      = float(data.get("rating", 0.0)),
        pages       = int(data.get("pages", 0)),
        year        = int(data.get("year", 2000))
    )

    db.session.add(book)
    db.session.commit()

    return jsonify({"message": "Book added", "book": book.to_dict()}), 201


# ─── UPDATE BOOK (Admin only) ────────────────────────────────
@books_bp.route("/<int:book_id>", methods=["PUT"])
@jwt_required()
def update_book(book_id):
    user_id = get_jwt_identity()
    if not is_admin(user_id):
        return jsonify({"error": "Admin access required"}), 403

    book = Book.query.get_or_404(book_id)
    data = request.get_json()

    # Validate rating if provided
    if data.get("rating") is not None:
        rating_error = validate_rating(data.get("rating"))
        if rating_error:
            return jsonify({"error": rating_error}), 400

    # Validate year if provided
    if data.get("year") is not None:
        year_error = validate_year(data.get("year"))
        if year_error:
            return jsonify({"error": year_error}), 400

    book.title       = data.get("title",       book.title)
    book.author      = data.get("author",      book.author)
    book.genre       = data.get("genre",       book.genre)
    book.description = data.get("description", book.description)
    book.cover_url   = data.get("cover_url",   book.cover_url)
    book.read_url    = data.get("read_url",    book.read_url)
    book.rating      = float(data.get("rating", book.rating))
    book.pages       = int(data.get("pages",   book.pages))
    book.year        = int(data.get("year",    book.year))

    db.session.commit()

    return jsonify({"message": "Book updated", "book": book.to_dict()}), 200


# ─── DELETE BOOK (Admin only) ────────────────────────────────
@books_bp.route("/<int:book_id>", methods=["DELETE"])
@jwt_required()
def delete_book(book_id):
    user_id = get_jwt_identity()
    if not is_admin(user_id):
        return jsonify({"error": "Admin access required"}), 403

    book = Book.query.get_or_404(book_id)
    db.session.delete(book)
    db.session.commit()

    return jsonify({"message": f"Book '{book.title}' deleted"}), 200