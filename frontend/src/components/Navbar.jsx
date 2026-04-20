import { Link, useNavigate, useLocation } from "react-router-dom";
import { useAuth } from "../context/AuthContext";

export default function Navbar() {
  const { user, logout } = useAuth();
  const navigate = useNavigate();
  const location = useLocation();

  const handleLogout = () => {
    logout();
    navigate("/login");
  };

  const isActive = (path) =>
    location.pathname === path ? "nav-link active" : "nav-link";

  return (
    <nav style={styles.nav}>
      <div style={styles.inner}>
        {/* Logo */}
        <Link to="/" style={styles.logo}>
          📚 <span style={styles.logoText}>Get Your Recomendation</span>
        </Link>

        {/* Links */}
        {user && (
          <div style={styles.links}>
            <Link to="/" className={isActive("/")}>
              Home
            </Link>
            <Link to="/browse" className={isActive("/browse")}>
              Browse
            </Link>
            {user.is_admin && (
              <Link to="/admin" className={isActive("/admin")}>
                <span style={styles.adminBadge}>Admin</span>
              </Link>
            )}
          </div>
        )}

        {/* Right side */}
        <div style={styles.right}>
          {user ? (
            <>
              <span style={styles.username}>👤 {user.username}</span>
              <button
                className="btn btn-secondary btn-sm"
                onClick={handleLogout}
              >
                Logout
              </button>
            </>
          ) : (
            <>
              <Link to="/login">
                <button className="btn btn-secondary btn-sm">Login</button>
              </Link>
              <Link to="/register">
                <button className="btn btn-primary btn-sm">Sign Up</button>
              </Link>
            </>
          )}
        </div>
      </div>

      <style>{`
        .nav-link {
          color: #94a3b8;
          font-size: 14px;
          font-weight: 500;
          padding: 6px 12px;
          border-radius: 6px;
          transition: all 0.2s;
        }
        .nav-link:hover, .nav-link.active {
          color: #e2e8f0;
          background: #22263a;
        }
      `}</style>
    </nav>
  );
}

const styles = {
  nav: {
    background: "#1a1d27",
    borderBottom: "1px solid #2e3347",
    position: "sticky",
    top: 0,
    zIndex: 100,
  },
  inner: {
    maxWidth: "1280px",
    margin: "0 auto",
    padding: "0 24px",
    height: "64px",
    display: "flex",
    alignItems: "center",
    justifyContent: "space-between",
    gap: "24px",
  },
  logo: {
    display: "flex",
    alignItems: "center",
    gap: "8px",
    fontSize: "20px",
  },
  logoText: {
    fontWeight: 700,
    background: "linear-gradient(135deg, #6c63ff, #a78bfa)",
    WebkitBackgroundClip: "text",
    WebkitTextFillColor: "transparent",
  },
  links: {
    display: "flex",
    alignItems: "center",
    gap: "4px",
    flex: 1,
    marginLeft: "24px",
  },
  adminBadge: {
    background: "rgba(239,68,68,0.15)",
    color: "#ef4444",
    padding: "3px 10px",
    borderRadius: "20px",
    fontSize: "13px",
    fontWeight: 600,
  },
  right: {
    display: "flex",
    alignItems: "center",
    gap: "12px",
  },
  username: {
    color: "#94a3b8",
    fontSize: "14px",
  },
};
