import { useEffect, useState } from "react";
import api from "../api/axiosInstance";
import HistoryTable from "../components/HistoryTable";
import { ScanResult } from "../types";

export default function History() {
  const [scans, setScans] = useState<ScanResult[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  useEffect(() => {
    api
      .get<ScanResult[]>("/scan/history")
      .then((res) => setScans(res.data))
      .catch(() => setError("couldn't load scan history"))
      .finally(() => setLoading(false));
  }, []);

  return (
    <div style={{ maxWidth: 960, margin: "0 auto", padding: "40px 20px" }}>
      <div className="eyebrow" style={{ marginBottom: 8 }}>scan log</div>
      <h1 style={{ fontFamily: "var(--font-display)", fontSize: "2rem", marginTop: 0, marginBottom: 28 }}>
        Past checks
      </h1>

      {loading && <div className="eyebrow">loading...</div>}
      {error && <div className="error-text">{error}</div>}
      {!loading && !error && <HistoryTable scans={scans} />}
    </div>
  );
}
