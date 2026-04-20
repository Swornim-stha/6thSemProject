from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from models.book import Book
import numpy as np

rec_bp = Blueprint("recommendations", __name__)


def build_tfidf_matrix(books):
    """
    Build a TF-IDF matrix from book metadata.
    Combines title, author, genre, and description into one corpus.
    Genre and author are repeated to give them more weight.
    """
    corpus = []
    for book in books:
        text = (
            f"{book.title} "
            f"{book.author} {book.author} "
            f"{book.genre} {book.genre} {book.genre} "
            f"{book.description}"
        )
        corpus.append(text)
    
    vectorizer = TfidfVectorizer(
        stop_words="english",
        ngram_range=(1, 2),   # unigrams + bigrams
        max_features=5000,
        min_df=1
    )
    matrix = vectorizer.fit_transform(corpus)
    return matrix


# ─── GET RECOMMENDATIONS FOR A BOOK ─────────────────────────
@rec_bp.route("/<int:book_id>", methods=["GET"])
def get_recommendations(book_id):
    limit = request.args.get("limit", 8, type=int)

    # Fetch all books
    books = Book.query.all()
    if not books:
        return jsonify({"recommendations": []}), 200

    # Find the index of the target book
    book_index = None
    for i, b in enumerate(books):
        if b.id == book_id:
            book_index = i
            break

    if book_index is None:
        return jsonify({"error": "Book not found"}), 404

    # Build TF-IDF matrix
    matrix = build_tfidf_matrix(books)

    # Compute cosine similarity for target book vs all others
    target_vector  = matrix[book_index]
    similarity_scores = cosine_similarity(target_vector, matrix).flatten()

    # Get top N similar books (exclude the book itself)
    similar_indices = np.argsort(similarity_scores)[::-1]
    similar_indices = [i for i in similar_indices if i != book_index][:limit]

    recommendations = []
    for i in similar_indices:
        book_dict = books[i].to_dict()
        book_dict["similarity_score"] = round(float(similarity_scores[i]), 4)
        recommendations.append(book_dict)

    return jsonify({
        "book_id":         book_id,
        "recommendations": recommendations
    }), 200


# ─── GET RECOMMENDATIONS BY GENRE ────────────────────────────
@rec_bp.route("/genre/<string:genre>", methods=["GET"])
def get_by_genre(genre):
    limit = request.args.get("limit", 8, type=int)

    books = Book.query.filter(
        Book.genre.ilike(f"%{genre}%")
    ).order_by(Book.rating.desc()).limit(limit).all()

    return jsonify({
        "genre":           genre,
        "recommendations": [b.to_dict() for b in books]
    }), 200


# ─── GET PERSONALIZED RECOMMENDATIONS (based on user history) ─
@rec_bp.route("/personalized", methods=["GET"])
@jwt_required()
def personalized():
    """
    Returns top-rated books from 3 random genres as
    personalized picks — extendable with real user history later.
    """
    import random

    limit  = request.args.get("limit", 12, type=int)

    # Get all distinct genres
    from extensions import db
    genres = db.session.query(Book.genre).distinct().all()
    genres = [g[0] for g in genres]

    # Pick 3 random genres
    selected_genres = random.sample(genres, min(3, len(genres)))

    results = []
    per_genre = limit // len(selected_genres)

    for genre in selected_genres:
        books = Book.query.filter_by(genre=genre)\
                    .order_by(Book.rating.desc())\
                    .limit(per_genre).all()
        results.extend([b.to_dict() for b in books])

    random.shuffle(results)

    return jsonify({
        "recommendations": results,
        "based_on_genres": selected_genres
    }), 200


# ─── GET TOP RATED BOOKS ─────────────────────────────────────
@rec_bp.route("/top-rated", methods=["GET"])
def top_rated():
    limit = request.args.get("limit", 10, type=int)
    genre = request.args.get("genre", "", type=str)

    query = Book.query
    if genre:
        query = query.filter(Book.genre.ilike(f"%{genre}%"))

    books = query.order_by(Book.rating.desc()).limit(limit).all()

    return jsonify({
        "top_rated": [b.to_dict() for b in books]
    }), 200


# ─── SEARCH WITH SMART RANKING ───────────────────────────────
@rec_bp.route("/search", methods=["GET"])
def smart_search():
    query_str = request.args.get("q", "", type=str)
    limit     = request.args.get("limit", 10, type=int)

    if not query_str:
        return jsonify({"error": "Query parameter 'q' is required"}), 400

    books = Book.query.all()
    if not books:
        return jsonify({"results": []}), 200

    # Build matrix and transform query
    matrix = build_tfidf_matrix(books)

    vectorizer = TfidfVectorizer(
        stop_words="english",
        ngram_range=(1, 2),
        max_features=5000,
        min_df=1
    )
    vectorizer.fit([
        f"{b.title} {b.author} {b.genre} {b.description}"
        for b in books
    ])

    try:
        query_vector    = vectorizer.transform([query_str])
        matrix_refitted = vectorizer.transform([
            f"{b.title} {b.author} {b.genre} {b.description}"
            for b in books
        ])
        scores  = cosine_similarity(query_vector, matrix_refitted).flatten()
        indices = np.argsort(scores)[::-1][:limit]
        results = []
        for i in indices:
            if scores[i] > 0:
                book_dict = books[i].to_dict()
                book_dict["relevance_score"] = round(float(scores[i]), 4)
                results.append(book_dict)
    except Exception:
        results = []

    return jsonify({"results": results, "query": query_str}), 200