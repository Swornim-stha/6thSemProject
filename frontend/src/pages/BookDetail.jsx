import { useState, useEffect } from "react";
import { useParams, useNavigate } from "react-router-dom";
import api from "../api/axios";
import { BookCard } from "./Home";

export default function BookDetail() {
  const { id } = useParams();
  const navigate = useNavigate();
  const [book, setBook] = useState(null);
  const [recs, setRecs] = useState([]);
  const [loading, setLoading] = useState(true);
  const [recLoading, setRecLoading] = useState(true);

  useEffect(() => {
    window.scrollTo(0, 0);
    fetchBook();
  }, [id]);

  const fetchBook = async () => {
    setLoading(true);
    setRecLoading(true);
    try {
      const res = await api.get(`/books/${id}`);
      setBook(res.data.book);
      fetchRecommendations();
    } catch (err) {
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  const fetchRecommendations = async () => {
    try {
      const res = await api.get(`/recommendations/${id}?limit=8`);
      setRecs(res.data.recommendations);
    } catch (err) {
      console.error(err);
    } finally {
      setRecLoading(false);
    }
  };

  if (loading) return <div className="spinner" />;
  if (!book)
    return (
      <div className="empty-state" style={{ marginTop: "80px" }}>
        <h3>Book not found</h3>
        <button
          className="btn btn-primary"
          style={{ marginTop: "16px" }}
          onClick={() => navigate("/browse")}
        >
          ← Back to Browse
        </button>
      </div>
    );

  return (
    <div style={styles.page}>
      {/* ── Back Button ── */}
      <button
        className="btn btn-secondary btn-sm"
        onClick={() => navigate(-1)}
        style={styles.backBtn}
      >
        ← Go Back
      </button>

      {/* ── Book Hero ── */}
      <div style={styles.hero}>
        {/* Cover */}
        <div style={styles.coverWrap}>
          <img
            src={
              book.cover_url ||
              `https://placehold.co/300x450/22263a/6c63ff?text=${encodeURIComponent(book.title)}`
            }
            alt={book.title}
            style={styles.cover}
            onError={(e) => {
              e.target.src = `https://placehold.co/300x450/22263a/6c63ff?text=${encodeURIComponent(book.genre)}`;
            }}
          />
        </div>

        {/* Info */}
        <div style={styles.info}>
          <span className="badge badge-genre" style={{ marginBottom: "12px" }}>
            {book.genre}
          </span>

          <h1 style={styles.title}>{book.title}</h1>
          <p style={styles.author}>by {book.author}</p>

          {/* Stats Row */}
          <div style={styles.statsRow}>
            <StatBadge icon="⭐" label="Rating" value={`${book.rating} / 5`} />
            <StatBadge icon="📄" label="Pages" value={book.pages} />
            <StatBadge icon="📅" label="Published" value={book.year} />
          </div>

          {/* Description */}
          <div style={styles.descBox}>
            <h3 style={styles.descTitle}>About this book</h3>
            <p style={styles.desc}>{book.description}</p>
            {book.read_url && (
              <a
                href={book.read_url}
                target="_blank"
                rel="noopener noreferrer"
                style={styles.readLink}
              >
                📖 Read Book Online →
              </a>
            )}
          </div>

          {/* Actions */}
          <div style={styles.actions}>
            <button
              className="btn btn-primary"
              onClick={() => navigate("/browse")}
            >
              🔍 Browse More Books
            </button>
            <button
              className="btn btn-secondary"
              onClick={() => navigate(`/browse?genre=${book.genre}`)}
            >
              More {book.genre} Books
            </button>
          </div>
        </div>
      </div>

      {/* ── Divider ── */}
      <div style={styles.divider} />

      {/* ── AI Recommendations ── */}
      <section>
        <div style={styles.recHeader}>
          <h2 className="section-title">
            TF-IDF + Cosine Similarity Recommendations
            <span style={styles.recSubtitle}>
              Based on TF-IDF + Cosine Similarity
            </span>
          </h2>
        </div>

        {recLoading ? (
          <div className="spinner" />
        ) : recs.length === 0 ? (
          <div className="empty-state">
            <h3>No recommendations found</h3>
          </div>
        ) : (
          <>
            <div className="grid-books">
              {recs.map((rec) => (
                <div key={rec.id} style={styles.recCard}>
                  <BookCard
                    book={rec}
                    onClick={() => navigate(`/book/${rec.id}`)}
                  />
                  {rec.similarity_score !== undefined && (
                    <div style={styles.simScore}>
                      <div
                        style={{
                          ...styles.simBar,
                          width: `${Math.round(rec.similarity_score * 100)}%`,
                        }}
                      />
                      <span style={styles.simLabel}>
                        {Math.round(rec.similarity_score * 100)}% match
                      </span>
                    </div>
                  )}
                </div>
              ))}
            </div>
          </>
        )}
      </section>
    </div>
  );
}

// ── Sub-components ────────────────────────────────────────────

function StatBadge({ icon, label, value }) {
  return (
    <div style={statStyles.wrap}>
      <span style={statStyles.icon}>{icon}</span>
      <div>
        <p style={statStyles.label}>{label}</p>
        <p style={statStyles.value}>{value}</p>
      </div>
    </div>
  );
}

// ── Styles ────────────────────────────────────────────────────

const styles = {
  page: {
    maxWidth: "1280px",
    margin: "0 auto",
    padding: "32px 24px",
    display: "flex",
    flexDirection: "column",
    gap: "40px",
  },
  backBtn: {
    alignSelf: "flex-start",
  },
  hero: {
    display: "flex",
    gap: "48px",
    flexWrap: "wrap",
  },
  coverWrap: {
    flexShrink: 0,
  },
  cover: {
    width: "240px",
    height: "360px",
    objectFit: "cover",
    borderRadius: "16px",
    boxShadow: "0 20px 60px rgba(0,0,0,0.5)",
  },
  info: {
    flex: 1,
    minWidth: "280px",
    display: "flex",
    flexDirection: "column",
    gap: "16px",
  },
  title: {
    fontSize: "32px",
    fontWeight: 800,
    lineHeight: 1.2,
    color: "#e2e8f0",
  },
  author: {
    fontSize: "18px",
    color: "#94a3b8",
  },
  statsRow: {
    display: "flex",
    gap: "16px",
    flexWrap: "wrap",
  },
  descBox: {
    background: "#1a1d27",
    border: "1px solid #2e3347",
    borderRadius: "12px",
    padding: "20px",
  },
  descTitle: {
    fontSize: "14px",
    fontWeight: 700,
    color: "#94a3b8",
    marginBottom: "10px",
    textTransform: "uppercase",
    letterSpacing: "0.05em",
  },
  desc: {
    color: "#cbd5e1",
    fontSize: "15px",
    lineHeight: 1.7,
  },
  readLink: {
    display: "inline-block",
    marginTop: "12px",
    color: "#6c63ff",
    textDecoration: "none",
    fontSize: "15px",
    fontWeight: 600,
    padding: "8px 16px",
    borderRadius: "6px",
    background: "rgba(108, 99, 255, 0.1)",
    transition: "all 0.2s ease",
    cursor: "pointer",
  },
  actions: {
    display: "flex",
    gap: "12px",
    flexWrap: "wrap",
  },
  divider: {
    height: "1px",
    background: "#2e3347",
  },
  recHeader: {
    marginBottom: "20px",
  },
  recSubtitle: {
    fontSize: "13px",
    fontWeight: 400,
    color: "#6c63ff",
    marginLeft: "10px",
    background: "rgba(108,99,255,0.1)",
    padding: "2px 10px",
    borderRadius: "20px",
  },
  recCard: {
    display: "flex",
    flexDirection: "column",
    gap: "8px",
  },
  simScore: {
    background: "#1a1d27",
    border: "1px solid #2e3347",
    borderRadius: "8px",
    padding: "8px 10px",
    position: "relative",
    overflow: "hidden",
  },
  simBar: {
    position: "absolute",
    top: 0,
    left: 0,
    bottom: 0,
    background: "rgba(108,99,255,0.15)",
    borderRadius: "8px",
    transition: "width 0.6s ease",
  },
  simLabel: {
    position: "relative",
    fontSize: "12px",
    fontWeight: 700,
    color: "#a78bfa",
  },
};

const statStyles = {
  wrap: {
    display: "flex",
    alignItems: "center",
    gap: "10px",
    background: "#1a1d27",
    border: "1px solid #2e3347",
    borderRadius: "10px",
    padding: "12px 16px",
  },
  icon: { fontSize: "20px" },
  label: {
    fontSize: "11px",
    color: "#94a3b8",
    textTransform: "uppercase",
    letterSpacing: "0.05em",
  },
  value: { fontSize: "15px", fontWeight: 700, color: "#e2e8f0" },
};
