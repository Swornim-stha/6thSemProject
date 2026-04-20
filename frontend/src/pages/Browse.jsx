import { useState, useEffect, useCallback } from "react";
import { useNavigate, useSearchParams } from "react-router-dom";
import api from "../api/axios";
import { BookCard } from "./Home";

export default function Browse() {
  const navigate = useNavigate();
  const [searchParams, setSearchParams] = useSearchParams();

  const [books, setBooks] = useState([]);
  const [genres, setGenres] = useState([]);
  const [loading, setLoading] = useState(true);
  const [total, setTotal] = useState(0);
  const [pages, setPages] = useState(1);

  const [filters, setFilters] = useState({
    search: searchParams.get("search") || "",
    genre: searchParams.get("genre") || "",
    sort_by: searchParams.get("sort_by") || "title",
    page: parseInt(searchParams.get("page") || "1"),
  });

  useEffect(() => {
    fetchGenres();
  }, []);

  useEffect(() => {
    fetchBooks();
    // Sync filters to URL
    const params = {};
    if (filters.search) params.search = filters.search;
    if (filters.genre) params.genre = filters.genre;
    if (filters.sort_by) params.sort_by = filters.sort_by;
    if (filters.page > 1) params.page = filters.page;
    setSearchParams(params);
  }, [filters]);

  const fetchGenres = async () => {
    try {
      const res = await api.get("/books/genres");
      setGenres(res.data.genres);
    } catch (err) {
      console.error(err);
    }
  };

  const fetchBooks = async () => {
    setLoading(true);
    try {
      const res = await api.get("/books/", {
        params: {
          search: filters.search,
          genre: filters.genre,
          sort_by: filters.sort_by,
          page: filters.page,
          per_page: 20,
        },
      });
      setBooks(res.data.books);
      setTotal(res.data.total);
      setPages(res.data.pages);
    } catch (err) {
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  const updateFilter = (key, value) => {
    setFilters((prev) => ({
      ...prev,
      [key]: value,
      page: key === "page" ? value : 1, // reset page on filter change
    }));
  };

  const clearFilters = () => {
    setFilters({ search: "", genre: "", sort_by: "title", page: 1 });
  };

  const hasActiveFilters = filters.search || filters.genre;

  return (
    <div style={styles.page}>
      {/* ── Header ── */}
      <div style={styles.header}>
        <div>
          <h1 style={styles.title}>Browse Books</h1>
          <p style={styles.subtitle}>
            {total} book{total !== 1 ? "s" : ""} found
            {filters.genre ? ` in ${filters.genre}` : ""}
            {filters.search ? ` matching "${filters.search}"` : ""}
          </p>
        </div>
        <button
          className="btn btn-secondary btn-sm"
          onClick={() => navigate("/")}
        >
          ← Back to Home
        </button>
      </div>

      {/* ── Filters Bar ── */}
      <div style={styles.filtersBar}>
        {/* Search */}
        <div style={styles.searchWrap}>
          <span style={styles.searchIcon}>🔍</span>
          <input
            className="input"
            style={styles.searchInput}
            placeholder="Search by title or author..."
            value={filters.search}
            onChange={(e) => updateFilter("search", e.target.value)}
          />
          {filters.search && (
            <button
              style={styles.clearBtn}
              onClick={() => updateFilter("search", "")}
            >
              ✕
            </button>
          )}
        </div>

        {/* Genre */}
        <select
          className="input"
          style={styles.select}
          value={filters.genre}
          onChange={(e) => updateFilter("genre", e.target.value)}
        >
          <option value="">All Genres</option>
          {genres.map((g) => (
            <option key={g} value={g}>
              {g}
            </option>
          ))}
        </select>

        {/* Sort */}
        <select
          className="input"
          style={styles.select}
          value={filters.sort_by}
          onChange={(e) => updateFilter("sort_by", e.target.value)}
        >
          <option value="title">Sort: Title A-Z</option>
          <option value="author">Sort: Author A-Z</option>
          <option value="rating">Sort: Top Rated</option>
          <option value="year">Sort: Newest First</option>
        </select>

        {/* Clear */}
        {hasActiveFilters && (
          <button className="btn btn-secondary btn-sm" onClick={clearFilters}>
            Clear Filters
          </button>
        )}
      </div>

      {/* ── Genre Pills ── */}
      <div style={styles.pills}>
        <button
          className={`btn btn-sm ${!filters.genre ? "btn-primary" : "btn-secondary"}`}
          onClick={() => updateFilter("genre", "")}
        >
          All
        </button>
        {genres.map((g) => (
          <button
            key={g}
            className={`btn btn-sm ${filters.genre === g ? "btn-primary" : "btn-secondary"}`}
            onClick={() => updateFilter("genre", g)}
          >
            {g}
          </button>
        ))}
      </div>

      {/* ── Books Grid ── */}
      {loading ? (
        <div className="spinner" />
      ) : books.length === 0 ? (
        <div className="empty-state">
          <h3>No books found</h3>
          <p>Try adjusting your search or filters</p>
          <button
            className="btn btn-primary"
            style={{ marginTop: "16px" }}
            onClick={clearFilters}
          >
            Clear Filters
          </button>
        </div>
      ) : (
        <div className="grid-books">
          {books.map((book) => (
            <BookCard
              key={book.id}
              book={book}
              onClick={() => navigate(`/book/${book.id}`)}
            />
          ))}
        </div>
      )}

      {/* ── Pagination ── */}
      {pages > 1 && (
        <div style={styles.pagination}>
          <button
            className="btn btn-secondary btn-sm"
            disabled={filters.page <= 1}
            onClick={() => updateFilter("page", filters.page - 1)}
          >
            ← Previous
          </button>

          <div style={styles.pageNumbers}>
            {Array.from({ length: Math.min(pages, 7) }, (_, i) => {
              const pageNum = getPageNumber(i, filters.page, pages);
              return (
                <button
                  key={pageNum}
                  className={`btn btn-sm ${filters.page === pageNum ? "btn-primary" : "btn-secondary"}`}
                  onClick={() => updateFilter("page", pageNum)}
                >
                  {pageNum}
                </button>
              );
            })}
          </div>

          <button
            className="btn btn-secondary btn-sm"
            disabled={filters.page >= pages}
            onClick={() => updateFilter("page", filters.page + 1)}
          >
            Next →
          </button>
        </div>
      )}

      {/* ── Page Info ── */}
      {total > 0 && (
        <p style={styles.pageInfo}>
          Page {filters.page} of {pages} — showing {books.length} of {total}{" "}
          books
        </p>
      )}
    </div>
  );
}

// Smart page number generator
function getPageNumber(index, currentPage, totalPages) {
  if (totalPages <= 7) return index + 1;
  if (currentPage <= 4) return index + 1;
  if (currentPage >= totalPages - 3) return totalPages - 6 + index;
  return currentPage - 3 + index;
}

// ── Styles ────────────────────────────────────────────────────

const styles = {
  page: {
    maxWidth: "1280px",
    margin: "0 auto",
    padding: "32px 24px",
    display: "flex",
    flexDirection: "column",
    gap: "24px",
  },
  header: {
    display: "flex",
    justifyContent: "space-between",
    alignItems: "flex-start",
  },
  title: {
    fontSize: "28px",
    fontWeight: 800,
  },
  subtitle: {
    color: "#94a3b8",
    fontSize: "14px",
    marginTop: "4px",
  },
  filtersBar: {
    display: "flex",
    gap: "12px",
    flexWrap: "wrap",
    alignItems: "center",
    background: "#1a1d27",
    border: "1px solid #2e3347",
    borderRadius: "12px",
    padding: "16px",
  },
  searchWrap: {
    position: "relative",
    flex: "1",
    minWidth: "200px",
  },
  searchIcon: {
    position: "absolute",
    left: "12px",
    top: "50%",
    transform: "translateY(-50%)",
    fontSize: "14px",
  },
  searchInput: {
    paddingLeft: "36px",
    paddingRight: "32px",
  },
  clearBtn: {
    position: "absolute",
    right: "10px",
    top: "50%",
    transform: "translateY(-50%)",
    background: "none",
    border: "none",
    color: "#94a3b8",
    cursor: "pointer",
    fontSize: "14px",
    padding: "0",
  },
  select: {
    width: "auto",
    minWidth: "160px",
    cursor: "pointer",
  },
  pills: {
    display: "flex",
    flexWrap: "wrap",
    gap: "8px",
  },
  pagination: {
    display: "flex",
    justifyContent: "center",
    alignItems: "center",
    gap: "8px",
    marginTop: "16px",
  },
  pageNumbers: {
    display: "flex",
    gap: "4px",
  },
  pageInfo: {
    textAlign: "center",
    color: "#94a3b8",
    fontSize: "13px",
  },
};
