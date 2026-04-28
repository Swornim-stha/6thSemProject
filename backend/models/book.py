from extensions import db
import datetime

class Book(db.Model):
    __tablename__ = "books"
    __table_args__ = {'extend_existing': True}

    id          = db.Column(db.Integer, primary_key=True)
    title       = db.Column(db.String(255), nullable=False)
    author      = db.Column(db.String(255), nullable=False)
    genre       = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text, nullable=False)
    cover_url   = db.Column(db.String(500), default="")
    read_url    = db.Column(db.String(500), default="")
    rating      = db.Column(db.Float, default=0.0)
    pages       = db.Column(db.Integer, default=0)
    year        = db.Column(db.Integer, default=2000)
    created_at  = db.Column(db.DateTime, default=datetime.datetime.utcnow)

    def to_dict(self):
        return {
            "id":          self.id,
            "title":       self.title,
            "author":      self.author,
            "genre":       self.genre,
            "description": self.description,
            "cover_url":   self.cover_url,
            "read_url":    self.read_url,
            "rating":      self.rating,
            "pages":       self.pages,
            "year":        self.year,
            "created_at":  self.created_at.isoformat()
        }