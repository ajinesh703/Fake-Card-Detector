import { useState } from "react";
import { Link, useNavigate } from "react-router-dom";
import { useAuth } from "../context/AuthContext";

export default function Login() {
  const { login } = useAuth();
  const navigate = useNavigate();
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [error, setError] = useState("");
  const [busy, setBusy] = useState(false);

  async function handleSubmit(e: React.FormEvent) {
    e.preventDefault();
    setError("");
    setBusy(true);
    try {
      await login(email, password);
      navigate("/");
    } catch (err: any) {
      setError(err.response?.data?.detail || "login failed");
    } finally {
      setBusy(false);
    }
  }

  return (
    <div style={{ maxWidth: 380, margin: "80px auto", padding: "0 20px" }}>
      <div className="eyebrow" style={{ marginBottom: 8 }}>welcome back</div>
      <h1 style={{ fontFamily: "var(--font-display)", fontSize: "1.8rem", marginTop: 0 }}>Sign in</h1>

      <form onSubmit={handleSubmit} className="panel" style={{ padding: 24, display: "grid", gap: 14 }}>
        <input type="email" placeholder="email" value={email} onChange={(e) => setEmail(e.target.value)} required />
        <input
          type="password"
          placeholder="password"
          value={password}
          onChange={(e) => setPassword(e.target.value)}
          required
        />
        {error && <div className="error-text">{error}</div>}
        <button className="btn btn-primary" type="submit" disabled={busy}>
          {busy ? "signing in..." : "sign in"}
        </button>
      </form>

      <p className="eyebrow" style={{ marginTop: 16 }}>
        no account? <Link to="/register" style={{ color: "var(--scan)" }}>create one</Link>
      </p>
    </div>
  );
}
