import { Link, useNavigate } from "react-router-dom";
import { useAuth } from "../context/AuthContext";

export default function Navbar() {
  const { user, logout } = useAuth();
  const navigate = useNavigate();

  return (
    <nav
      style={{
        display: "flex",
        alignItems: "center",
        justifyContent: "space-between",
        padding: "18px 32px",
        borderBottom: "1px solid var(--hairline)",
      }}
    >
      <Link to="/" style={{ textDecoration: "none", color: "var(--text-primary)" }}>
        <div style={{ display: "flex", alignItems: "center", gap: 10 }}>
          <span
            style={{
              width: 9,
              height: 9,
              borderRadius: "50%",
              background: "var(--verify)",
              boxShadow: "0 0 8px var(--verify)",
            }}
          />
          <span style={{ fontFamily: "var(--font-display)", fontWeight: 700, fontSize: "1.1rem" }}>
            CardScope
          </span>
        </div>
      </Link>

      {user ? (
        <div style={{ display: "flex", alignItems: "center", gap: 18 }}>
          <Link to="/history" className="eyebrow" style={{ textDecoration: "none" }}>
            scan log
          </Link>
          <span className="eyebrow">{user.email}</span>
          <button
            className="btn"
            onClick={() => {
              logout();
              navigate("/login");
            }}
          >
            log out
          </button>
        </div>
      ) : (
        <Link to="/login" className="btn btn-primary" style={{ textDecoration: "none" }}>
          sign in
        </Link>
      )}
    </nav>
  );
}
