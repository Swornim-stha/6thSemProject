import { useNavigate } from "react-router-dom";

export default function NotFound() {
  const navigate = useNavigate();
  return (
    <div
      style={{
        minHeight: "calc(100vh - 64px)",
        display: "flex",
        flexDirection: "column",
        alignItems: "center",
        justifyContent: "center",
        gap: "16px",
      }}
    >
      <div style={{ fontSize: "72px" }}>📭</div>
      <h1 style={{ fontSize: "28px", fontWeight: 700 }}>Page Not Found</h1>
      <p style={{ color: "#94a3b8" }}>
        The page you're looking for doesn't exist.
      </p>
      <button className="btn btn-primary" onClick={() => navigate("/")}>
        ← Back to Home
      </button>
    </div>
  );
}
