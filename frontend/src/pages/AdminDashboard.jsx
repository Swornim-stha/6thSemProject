import { useState, useEffect } from "react";
import { useNavigate } from "react-router-dom";
import api from "../api/axios";

const EMPTY_FORM = {
  title: "",
  author: "",
  genre: "",
  description: "",
  cover_url: "",
  read_url: "",
  rating: "",
  pages: "",
  year: "",
};

const GENRES = [
  "Fiction",
  "Science Fiction",
  "Mystery",
  "Romance",
  "History",
  "Self-Help",
  "Fantasy",
  "Biography",
  "Thriller",
  "Philosophy",
];

export default function AdminDashboard() {
  const navigate = useNavigate();

  const [books, setBooks] = useState([]);
  const [total, setTotal] = useState(0);
  const [pages, setPages] = useState(1);
  const [page, setPage] = useState(1);
  const [search, setSearch] = useState("");
  const [loading, setLoading] = useState(true);
  const [modal, setModal] = useState(null); // 'add' | 'edit' | 'delete'
  const [selected, setSelected] = useState(null);
  const [form, setForm] = useState(EMPTY_FORM);
  const [formError, setFormError] = useState("");
  const [submitting, setSubmitting] = useState(false);
  const [toast, setToast] = useState(null);

  useEffect(() => {
    fetchBooks();
  }, [page, search]);

  const fetchBooks = async () => {
    setLoading(true);
    try {
      const res = await api.get("/books/", {
        params: { page, per_page: 15, search },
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

  const showToast = (msg, type = "success") => {
    setToast({ msg, type });
    setTimeout(() => setToast(null), 3000);
  };

  const openAdd = () => {
    setForm(EMPTY_FORM);
    setFormError("");
    setModal("add");
  };

  const openEdit = (book) => {
    setSelected(book);
    setForm({
      title: book.title,
      author: book.author,
      genre: book.genre,
      description: book.description,
      cover_url: book.cover_url || "",
      read_url: book.read_url || "",
      rating: book.rating,
      pages: book.pages,
      year: book.year,
    });
    setFormError("");
    setModal("edit");
  };

  const openDelete = (book) => {
    setSelected(book);
    setModal("delete");
  };

  const closeModal = () => {
    setModal(null);
    setSelected(null);
    setFormError("");
  };

  const handleFormChange = (e) =>
    setForm({ ...form, [e.target.name]: e.target.value });

  const validateForm = () => {
    if (!form.title.trim()) return "Title is required";
    if (!form.author.trim()) return "Author is required";
    if (!form.genre.trim()) return "Genre is required";
    if (!form.description.trim()) return "Description is required";
    if (
      form.rating &&
      (parseFloat(form.rating) < 0 || parseFloat(form.rating) > 5)
    )
      return "Rating must be between 0 and 5";
    if (form.year) {
      const year = parseInt(form.year);
      const currentYear = new Date().getFullYear();
      if (isNaN(year)) return "Year must be a valid number";
      if (year > currentYear)
        return `Year cannot be in the future (current year: ${currentYear})`;
    }
    return null;
  };

  const handleAdd = async () => {
    const err = validateForm();
    if (err) {
      setFormError(err);
      return;
    }
    setSubmitting(true);
    try {
      await api.post("/books/", {
        ...form,
        rating: parseFloat(form.rating) || 0,
        pages: parseInt(form.pages) || 0,
        year: parseInt(form.year) || 2000,
      });
      showToast(`"${form.title}" added successfully!`);
      closeModal();
      fetchBooks();
    } catch (err) {
      setFormError(err.response?.data?.error || "Failed to add book");
    } finally {
      setSubmitting(false);
    }
  };

  const handleEdit = async () => {
    const err = validateForm();
    if (err) {
      setFormError(err);
      return;
    }
    setSubmitting(true);
    try {
      await api.put(`/books/${selected.id}`, {
        ...form,
        rating: parseFloat(form.rating) || 0,
        pages: parseInt(form.pages) || 0,
        year: parseInt(form.year) || 2000,
      });
      showToast(`"${form.title}" updated successfully!`);
      closeModal();
      fetchBooks();
    } catch (err) {
      setFormError(err.response?.data?.error || "Failed to update book");
    } finally {
      setSubmitting(false);
    }
  };

  const handleDelete = async () => {
    setSubmitting(true);
    try {
      await api.delete(`/books/${selected.id}`);
      showToast(`"${selected.title}" deleted`, "danger");
      closeModal();
      fetchBooks();
    } catch (err) {
      setFormError(err.response?.data?.error || "Failed to delete book");
    } finally {
      setSubmitting(false);
    }
  };

  return (
    <div style={styles.page}>
      {/* ── Toast ── */}
      {toast && (
        <div
          style={{
            ...styles.toast,
            background: toast.type === "danger" ? "#ef4444" : "#10b981",
          }}
        >
          {toast.type === "success" ? "✅" : "🗑️"} {toast.msg}
        </div>
      )}

      {/* ── Header ── */}
      <div style={styles.header}>
        <div>
          <h1 style={styles.title}>Admin Dashboard</h1>
          <p style={styles.subtitle}>{total} books in database</p>
        </div>
        <div style={styles.headerActions}>
          <button
            className="btn btn-secondary btn-sm"
            onClick={() => navigate("/")}
          >
            ← Home
          </button>
          <button className="btn btn-primary" onClick={openAdd}>
            + Add Book
          </button>
        </div>
      </div>

      {/* ── Stats Row ── */}
      <div style={styles.statsRow}>
        <StatCard icon="📚" label="Total Books" value={total} />
        <StatCard icon="📄" label="Current Page" value={`${page} / ${pages}`} />
        <StatCard icon="🎭" label="Per Page" value={15} />
      </div>

      {/* ── Search ── */}
      <div style={styles.searchWrap}>
        <span style={styles.searchIcon}>🔍</span>
        <input
          className="input"
          style={{ paddingLeft: "36px" }}
          placeholder="Search books by title or author..."
          value={search}
          onChange={(e) => {
            setSearch(e.target.value);
            setPage(1);
          }}
        />
      </div>

      {/* ── Table ── */}
      {loading ? (
        <div className="spinner" />
      ) : books.length === 0 ? (
        <div className="empty-state">
          <h3>No books found</h3>
        </div>
      ) : (
        <div style={styles.tableWrap}>
          <table style={styles.table}>
            <thead>
              <tr style={styles.thead}>
                <th style={styles.th}>Title</th>
                <th style={styles.th}>Author</th>
                <th style={styles.th}>Genre</th>
                <th style={styles.th}>Rating</th>
                <th style={styles.th}>Year</th>
                <th style={styles.th}>Pages</th>
                <th style={styles.th}>Actions</th>
              </tr>
            </thead>
            <tbody>
              {books.map((book, i) => (
                <tr
                  key={book.id}
                  style={{
                    ...styles.tr,
                    background: i % 2 === 0 ? "#1a1d27" : "#0f1117",
                  }}
                >
                  <td style={styles.td}>
                    <div style={styles.bookTitle}>{book.title}</div>
                  </td>
                  <td style={{ ...styles.td, color: "#94a3b8" }}>
                    {book.author}
                  </td>
                  <td style={styles.td}>
                    <span className="badge badge-genre">{book.genre}</span>
                  </td>
                  <td style={styles.td}>
                    <span className="badge badge-rating">⭐ {book.rating}</span>
                  </td>
                  <td style={{ ...styles.td, color: "#94a3b8" }}>
                    {book.year}
                  </td>
                  <td style={{ ...styles.td, color: "#94a3b8" }}>
                    {book.pages}
                  </td>
                  <td style={styles.td}>
                    <div style={styles.actions}>
                      <button
                        className="btn btn-secondary btn-sm"
                        onClick={() => navigate(`/book/${book.id}`)}
                      >
                        View
                      </button>
                      <button
                        className="btn btn-primary btn-sm"
                        onClick={() => openEdit(book)}
                      >
                        Edit
                      </button>
                      <button
                        className="btn btn-danger btn-sm"
                        onClick={() => openDelete(book)}
                      >
                        Delete
                      </button>
                    </div>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}

      {/* ── Pagination ── */}
      {pages > 1 && (
        <div style={styles.pagination}>
          <button
            className="btn btn-secondary btn-sm"
            disabled={page <= 1}
            onClick={() => setPage(page - 1)}
          >
            ← Previous
          </button>
          <span style={styles.pageInfo}>
            Page {page} of {pages}
          </span>
          <button
            className="btn btn-secondary btn-sm"
            disabled={page >= pages}
            onClick={() => setPage(page + 1)}
          >
            Next →
          </button>
        </div>
      )}

      {/* ── Modals ── */}
      {(modal === "add" || modal === "edit") && (
        <Modal
          title={modal === "add" ? "➕ Add New Book" : "✏️ Edit Book"}
          onClose={closeModal}
        >
          <BookForm
            form={form}
            genres={GENRES}
            error={formError}
            submitting={submitting}
            onChange={handleFormChange}
            onSubmit={modal === "add" ? handleAdd : handleEdit}
            onCancel={closeModal}
            submitLabel={modal === "add" ? "Add Book" : "Save Changes"}
          />
        </Modal>
      )}

      {modal === "delete" && (
        <Modal title="🗑️ Delete Book" onClose={closeModal}>
          <div style={{ textAlign: "center", padding: "8px 0" }}>
            <p style={{ color: "#94a3b8", marginBottom: "8px" }}>
              Are you sure you want to delete:
            </p>
            <p
              style={{
                fontWeight: 700,
                fontSize: "18px",
                color: "#e2e8f0",
                marginBottom: "24px",
              }}
            >
              "{selected?.title}"
            </p>
            <p
              style={{
                color: "#ef4444",
                fontSize: "13px",
                marginBottom: "24px",
              }}
            >
              ⚠️ This action cannot be undone.
            </p>
            {formError && (
              <p style={{ color: "#ef4444", marginBottom: "16px" }}>
                {formError}
              </p>
            )}
            <div
              style={{ display: "flex", gap: "12px", justifyContent: "center" }}
            >
              <button className="btn btn-secondary" onClick={closeModal}>
                Cancel
              </button>
              <button
                className="btn btn-danger"
                onClick={handleDelete}
                disabled={submitting}
              >
                {submitting ? "Deleting..." : "Yes, Delete"}
              </button>
            </div>
          </div>
        </Modal>
      )}
    </div>
  );
}

// ── Modal Wrapper ─────────────────────────────────────────────
function Modal({ title, children, onClose }) {
  return (
    <div style={modalStyles.overlay} onClick={onClose}>
      <div style={modalStyles.box} onClick={(e) => e.stopPropagation()}>
        <div style={modalStyles.header}>
          <h2 style={modalStyles.title}>{title}</h2>
          <button style={modalStyles.closeBtn} onClick={onClose}>
            ✕
          </button>
        </div>
        <div style={modalStyles.body}>{children}</div>
      </div>
    </div>
  );
}

// ── Book Form ─────────────────────────────────────────────────
function BookForm({
  form,
  genres,
  error,
  submitting,
  onChange,
  onSubmit,
  onCancel,
  submitLabel,
}) {
  return (
    <div style={formStyles.wrap}>
      {error && <div style={formStyles.error}>{error}</div>}

      <div style={formStyles.grid}>
        <Field label="Title *">
          <input
            className="input"
            name="title"
            value={form.title}
            placeholder="Book title"
            onChange={onChange}
          />
        </Field>
        <Field label="Author *">
          <input
            className="input"
            name="author"
            value={form.author}
            placeholder="Author name"
            onChange={onChange}
          />
        </Field>
        <Field label="Genre *">
          <select
            className="input"
            name="genre"
            value={form.genre}
            onChange={onChange}
          >
            <option value="">Select genre</option>
            {genres.map((g) => (
              <option key={g} value={g}>
                {g}
              </option>
            ))}
          </select>
        </Field>
        <Field label="Rating (0-5)">
          <input
            className="input"
            name="rating"
            type="number"
            min="0"
            max="5"
            step="0.1"
            value={form.rating}
            placeholder="4.5"
            onChange={onChange}
          />
        </Field>
        <Field label="Pages">
          <input
            className="input"
            name="pages"
            type="number"
            value={form.pages}
            placeholder="300"
            onChange={onChange}
          />
        </Field>
        <Field label="Year">
          <input
            className="input"
            name="year"
            type="number"
            value={form.year}
            placeholder="2024"
            onChange={onChange}
          />
        </Field>
      </div>

      <Field label="Cover Image URL">
        <input
          className="input"
          name="cover_url"
          value={form.cover_url}
          placeholder="https://..."
          onChange={onChange}
        />
      </Field>

      <Field label="Read Book URL">
        <input
          className="input"
          name="read_url"
          value={form.read_url}
          placeholder="https://example.com/read-book"
          onChange={onChange}
        />
      </Field>

      <Field label="Description *">
        <textarea
          className="input"
          name="description"
          value={form.description}
          placeholder="Book description..."
          onChange={onChange}
          style={{ minHeight: "100px", resize: "vertical" }}
        />
      </Field>

      <div style={formStyles.actions}>
        <button className="btn btn-secondary" onClick={onCancel}>
          Cancel
        </button>
        <button
          className="btn btn-primary"
          onClick={onSubmit}
          disabled={submitting}
        >
          {submitting ? "Saving..." : submitLabel}
        </button>
      </div>
    </div>
  );
}

function Field({ label, children }) {
  return (
    <div style={{ display: "flex", flexDirection: "column", gap: "6px" }}>
      <label style={{ fontSize: "13px", fontWeight: 600, color: "#94a3b8" }}>
        {label}
      </label>
      {children}
    </div>
  );
}

function StatCard({ icon, label, value }) {
  return (
    <div style={statStyles.card}>
      <span style={{ fontSize: "24px" }}>{icon}</span>
      <span style={{ fontSize: "22px", fontWeight: 800 }}>{value}</span>
      <span style={{ fontSize: "12px", color: "#94a3b8" }}>{label}</span>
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
    gap: "24px",
  },
  toast: {
    position: "fixed",
    top: "80px",
    right: "24px",
    color: "#fff",
    padding: "12px 20px",
    borderRadius: "10px",
    fontWeight: 600,
    fontSize: "14px",
    zIndex: 999,
    boxShadow: "0 4px 20px rgba(0,0,0,0.3)",
    animation: "fadeIn 0.3s ease",
  },
  header: {
    display: "flex",
    justifyContent: "space-between",
    alignItems: "flex-start",
    flexWrap: "wrap",
    gap: "16px",
  },
  title: { fontSize: "28px", fontWeight: 800 },
  subtitle: { color: "#94a3b8", fontSize: "14px", marginTop: "4px" },
  headerActions: { display: "flex", gap: "12px", alignItems: "center" },
  statsRow: { display: "flex", gap: "16px", flexWrap: "wrap" },
  searchWrap: { position: "relative" },
  searchIcon: {
    position: "absolute",
    left: "12px",
    top: "50%",
    transform: "translateY(-50%)",
    fontSize: "14px",
  },
  tableWrap: {
    overflowX: "auto",
    borderRadius: "12px",
    border: "1px solid #2e3347",
  },
  table: { width: "100%", borderCollapse: "collapse" },
  thead: { background: "#22263a" },
  th: {
    padding: "14px 16px",
    textAlign: "left",
    fontSize: "12px",
    fontWeight: 700,
    color: "#94a3b8",
    textTransform: "uppercase",
    letterSpacing: "0.05em",
    whiteSpace: "nowrap",
  },
  tr: { transition: "background 0.15s" },
  td: { padding: "12px 16px", fontSize: "14px", color: "#e2e8f0" },
  bookTitle: {
    fontWeight: 600,
    maxWidth: "200px",
    overflow: "hidden",
    textOverflow: "ellipsis",
    whiteSpace: "nowrap",
  },
  actions: { display: "flex", gap: "8px" },
  pagination: {
    display: "flex",
    justifyContent: "center",
    alignItems: "center",
    gap: "16px",
  },
  pageInfo: { color: "#94a3b8", fontSize: "14px" },
};

const statStyles = {
  card: {
    background: "#1a1d27",
    border: "1px solid #2e3347",
    borderRadius: "12px",
    padding: "20px 28px",
    display: "flex",
    flexDirection: "column",
    alignItems: "center",
    gap: "4px",
    minWidth: "140px",
  },
};

const modalStyles = {
  overlay: {
    position: "fixed",
    inset: 0,
    background: "rgba(0,0,0,0.7)",
    display: "flex",
    alignItems: "center",
    justifyContent: "center",
    zIndex: 200,
    padding: "24px",
  },
  box: {
    background: "#1a1d27",
    border: "1px solid #2e3347",
    borderRadius: "16px",
    width: "100%",
    maxWidth: "600px",
    maxHeight: "90vh",
    overflow: "hidden",
    display: "flex",
    flexDirection: "column",
  },
  header: {
    display: "flex",
    justifyContent: "space-between",
    alignItems: "center",
    padding: "20px 24px",
    borderBottom: "1px solid #2e3347",
  },
  title: { fontSize: "18px", fontWeight: 700 },
  closeBtn: {
    background: "none",
    border: "none",
    color: "#94a3b8",
    cursor: "pointer",
    fontSize: "18px",
    padding: "4px",
  },
  body: { padding: "24px", overflowY: "auto" },
};

const formStyles = {
  wrap: { display: "flex", flexDirection: "column", gap: "16px" },
  grid: { display: "grid", gridTemplateColumns: "1fr 1fr", gap: "16px" },
  error: {
    background: "rgba(239,68,68,0.1)",
    border: "1px solid rgba(239,68,68,0.3)",
    color: "#ef4444",
    borderRadius: "8px",
    padding: "12px",
    fontSize: "14px",
  },
  actions: {
    display: "flex",
    justifyContent: "flex-end",
    gap: "12px",
    marginTop: "8px",
  },
};
