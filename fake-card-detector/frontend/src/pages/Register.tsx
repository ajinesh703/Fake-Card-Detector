import { useState } from "react";
import { Link, useNavigate } from "react-router-dom";
import { useAuth } from "../context/AuthContext";

export default function Register() {
  const { register } = useAuth();
  const navigate = useNavigate();
  const [name, setName] = useState("");
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [error, setError] = useState("");
  const [busy, setBusy] = useState(false);

  async function handleSubmit(e: React.FormEvent) {
    e.preventDefault();
    setError("");
    setBusy(true);
    try {
      await register(name, email, password);
      navigate("/");
    } catch (err: any) {
      setError(err.response?.data?.detail || "registration failed");
    } finally {
      setBusy(false);
    }
  }

  return (
    <div style={{ maxWidth: 380, margin: "80px auto", padding: "0 20px" }}>
      <div className="eyebrow" style={{ marginBottom: 8 }}>get started</div>
      <h1 style={{ fontFamily: "var(--font-display)", fontSize: "1.8rem", marginTop: 0 }}>Create account</h1>

      <form onSubmit={handleSubmit} className="panel" style={{ padding: 24, display: "grid", gap: 14 }}>
        <input placeholder="full name" value={name} onChange={(e) => setName(e.target.value)} required minLength={2} />
        <input type="email" placeholder="email" value={email} onChange={(e) => setEmail(e.target.value)} required />
        <input
          type="password"
          placeholder="password (min 6 characters)"
          value={password}
          onChange={(e) => setPassword(e.target.value)}
          required
          minLength={6}
        />
        {error && <div className="error-text">{error}</div>}
        <button className="btn btn-primary" type="submit" disabled={busy}>
          {busy ? "creating..." : "create account"}
        </button>
      </form>

      <p className="eyebrow" style={{ marginTop: 16 }}>
        already have an account? <Link to="/login" style={{ color: "var(--scan)" }}>sign in</Link>
      </p>
    </div>
  );
}
