import { ScanResult } from "../types";

const VERDICT_COLOR: Record<string, string> = {
  "Likely Authentic": "var(--verify)",
  Suspicious: "var(--amber)",
  "Likely Forged": "var(--alert)",
};

export default function HistoryTable({ scans }: { scans: ScanResult[] }) {
  if (scans.length === 0) {
    return (
      <div className="panel" style={{ padding: 30, textAlign: "center" }}>
        <div className="eyebrow">no scans yet</div>
        <p style={{ color: "var(--text-muted)", marginTop: 8 }}>
          run a check from the dashboard and it'll show up here.
        </p>
      </div>
    );
  }

  return (
    <div className="panel" style={{ padding: 0, overflow: "hidden" }}>
      <table style={{ width: "100%", borderCollapse: "collapse", fontSize: "0.88rem" }}>
        <thead>
          <tr style={{ borderBottom: "1px solid var(--hairline)" }}>
            {["file", "verdict", "risk", "scanned"].map((h) => (
              <th key={h} className="eyebrow" style={{ textAlign: "left", padding: "12px 18px" }}>
                {h}
              </th>
            ))}
          </tr>
        </thead>
        <tbody>
          {scans.map((s) => (
            <tr key={s.id} style={{ borderBottom: "1px solid var(--hairline)" }}>
              <td style={{ padding: "12px 18px", fontFamily: "var(--font-mono)" }}>{s.original_filename}</td>
              <td style={{ padding: "12px 18px", color: VERDICT_COLOR[s.verdict], fontWeight: 600 }}>
                {s.verdict}
              </td>
              <td style={{ padding: "12px 18px", fontFamily: "var(--font-mono)" }}>{s.confidence}%</td>
              <td style={{ padding: "12px 18px", color: "var(--text-muted)" }}>
                {new Date(s.created_at).toLocaleString()}
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
