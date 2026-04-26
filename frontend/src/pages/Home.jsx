import { useState, useEffect } from "react";
import { useNavigate } from "react-router-dom";
import { useAuth } from "../context/AuthContext";
import api from "../api/axios";

export default function Home() {
  const { user } = useAuth();
  const navigate = useNavigate();
  const [topRated, setTopRated] = useState([]);
  const [personalized, setPersonalized] = useState([]);
  const [genres, setGenres] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchAll();
  }, []);

  const fetchAll = async () => {
    try {
      const [topRes, recRes, genreRes] = await Promise.all([
        api.get("/recommendations/top-rated?limit=8"),
        api.get("/recommendations/personalized?limit=12"),
        api.get("/books/genres"),
      ]);
      setTopRated(topRes.data.top_rated);
      setPersonalized(recRes.data.recommendations);
      setGenres(genreRes.data.genres);
    } catch (err) {
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  if (loading) return <div className="spinner" />;

  return (
    <div style={styles.page}>
      {/* ── Hero ── */}
      <section style={styles.hero}>
        <div style={styles.heroInner}>
          <h1 style={styles.heroTitle}>
            Hello, <span style={styles.heroAccent}>{user?.username}</span>
          </h1>
          <p style={styles.heroSub}>
            Discover books tailored to your taste using TF-IDF and cosine
            similarity algorithms. Dive into personalized
          </p>
          <div style={styles.heroActions}>
            <button
              className="btn btn-primary"
              onClick={() => navigate("/browse")}
            >
              🔍 Browse All Books
            </button>
          </div>
        </div>
        <div style={styles.heroStats}>
          <StatCard icon="📚" label="Total Books" value="1,000+" />
          <StatCard icon="🎭" label="Genres" value={genres.length} />
          <StatCard icon="⭐" label="Top Rated" value="4.5+" />
        </div>
      </section>

      {/* ── Genre Pills ── */}
      <section style={styles.section}>
        <h2 className="section-title">📂 Browse by Genre</h2>
        <div style={styles.genrePills}>
          {genres.map((g) => (
            <button
              key={g}
              className="btn btn-secondary btn-sm"
              onClick={() => navigate(`/browse?genre=${g}`)}
              style={styles.pill}
            >
              {genreIcon(g)} {g}
            </button>
          ))}
        </div>
      </section>

      {/* ── Top Rated ── */}
      <section style={styles.section}>
        <div style={styles.sectionHeader}>
          <h2 className="section-title">⭐ Top Rated Books</h2>
          <button
            className="btn btn-secondary btn-sm"
            onClick={() => navigate("/browse?sort_by=rating")}
          >
            View All →
          </button>
        </div>
        <div className="grid-books">
          {topRated.map((book) => (
            <BookCard
              key={book.id}
              book={book}
              onClick={() => navigate(`/book/${book.id}`)}
            />
          ))}
        </div>
      </section>

      {/* ── Personalized ── */}
      <section style={styles.section}>
        <div style={styles.sectionHeader}>
          <h2 className="section-title">✨ Recommended For You</h2>
          <button
            className="btn btn-secondary btn-sm"
            onClick={() => navigate("/browse")}
          >
            Explore More →
          </button>
        </div>
        <div className="grid-books">
          {personalized.map((book) => (
            <BookCard
              key={book.id}
              book={book}
              onClick={() => navigate(`/book/${book.id}`)}
            />
          ))}
        </div>
      </section>
    </div>
  );
}

// ── Sub-components ────────────────────────────────────────────

function StatCard({ icon, label, value }) {
  return (
    <div style={statStyles.card}>
      <span style={statStyles.icon}>{icon}</span>
      <span style={statStyles.value}>{value}</span>
      <span style={statStyles.label}>{label}</span>
    </div>
  );
}

export function BookCard({ book, onClick }) {
  return (
    <div style={cardStyles.card} onClick={onClick}>
      <div style={cardStyles.cover}>
        <img
          src={book.cover_url}
          alt={book.title}
          style={cardStyles.img}
          loading="lazy"
          onError={(e) => {
            e.target.onerror = null;
            e.target.src = `https://placehold.co/300x450/22263a/a78bfa?text=${encodeURIComponent(book.title.slice(0, 15))}`;
          }}
        />
        <div style={cardStyles.ratingBadge}>⭐ {book.rating}</div>
      </div>
      <div style={cardStyles.info}>
        <p style={cardStyles.title}>{book.title}</p>
        <p style={cardStyles.author}>{book.author}</p>
        <span className="badge badge-genre">{book.genre}</span>
      </div>
    </div>
  );
}

function genreIcon(genre) {
  const map = {
    Fiction: "📖",
    "Science Fiction": "🚀",
    Mystery: "🔍",
    Romance: "💕",
    History: "🏛️",
    "Self-Help": "💡",
    Fantasy: "🧙",
    Biography: "👤",
    Thriller: "🔥",
    Philosophy: "🧠",
  };
  return map[genre] || "📚";
}

// ── Styles ────────────────────────────────────────────────────

const styles = {
  page: {
    maxWidth: "1280px",
    margin: "0 auto",
    padding: "32px 24px",
    display: "flex",
    flexDirection: "column",
    gap: "48px",
  },
  hero: {
    background: "linear-gradient(135deg, #1a1d27 0%, #22263a 100%)",
    border: "1px solid #2e3347",
    borderRadius: "20px",
    padding: "48px",
    display: "flex",
    flexDirection: "column",
    gap: "32px",
  },
  heroInner: {},
  heroTitle: {
    fontSize: "36px",
    fontWeight: 800,
    lineHeight: 1.2,
  },
  heroAccent: {
    background: "linear-gradient(135deg, #6c63ff, #a78bfa)",
    WebkitBackgroundClip: "text",
    WebkitTextFillColor: "transparent",
  },
  heroSub: {
    color: "#94a3b8",
    fontSize: "16px",
    marginTop: "12px",
    maxWidth: "500px",
  },
  heroActions: {
    marginTop: "24px",
    display: "flex",
    gap: "12px",
  },
  heroStats: {
    display: "flex",
    gap: "16px",
    flexWrap: "wrap",
  },
  section: {},
  sectionHeader: {
    display: "flex",
    justifyContent: "space-between",
    alignItems: "center",
    marginBottom: "20px",
  },
  genrePills: {
    display: "flex",
    flexWrap: "wrap",
    gap: "10px",
  },
  pill: {
    fontSize: "13px",
  },
};

const statStyles = {
  card: {
    background: "#0f1117",
    border: "1px solid #2e3347",
    borderRadius: "12px",
    padding: "20px 28px",
    display: "flex",
    flexDirection: "column",
    alignItems: "center",
    gap: "4px",
    minWidth: "120px",
  },
  icon: { fontSize: "24px" },
  value: { fontSize: "24px", fontWeight: 800, color: "#e2e8f0" },
  label: { fontSize: "12px", color: "#94a3b8" },
};

const cardStyles = {
  card: {
    background: "#1a1d27",
    border: "1px solid #2e3347",
    borderRadius: "12px",
    overflow: "hidden",
    cursor: "pointer",
    transition: "all 0.2s ease",
    ":hover": { transform: "translateY(-4px)" },
  },
  cover: {
    position: "relative",
    paddingTop: "140%",
    overflow: "hidden",
    background: "#22263a",
  },
  img: {
    position: "absolute",
    top: 0,
    left: 0,
    width: "100%",
    height: "100%",
    objectFit: "cover",
  },
  ratingBadge: {
    position: "absolute",
    top: "8px",
    right: "8px",
    background: "rgba(0,0,0,0.7)",
    color: "#f59e0b",
    fontSize: "12px",
    fontWeight: 700,
    padding: "3px 8px",
    borderRadius: "20px",
  },
  info: {
    padding: "12px",
    display: "flex",
    flexDirection: "column",
    gap: "4px",
  },
  title: {
    fontSize: "13px",
    fontWeight: 700,
    color: "#e2e8f0",
    overflow: "hidden",
    textOverflow: "ellipsis",
    whiteSpace: "nowrap",
  },
  author: {
    fontSize: "12px",
    color: "#94a3b8",
    overflow: "hidden",
    textOverflow: "ellipsis",
    whiteSpace: "nowrap",
  },
};
