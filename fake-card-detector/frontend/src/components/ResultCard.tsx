import { ScanResult } from "../types";

const VERDICT_COLOR: Record<string, string> = {
  "Likely Authentic": "var(--verify)",
  Suspicious: "var(--amber)",
  "Likely Forged": "var(--alert)",
};

export default function ResultCard({ result }: { result: ScanResult }) {
  const color = VERDICT_COLOR[result.verdict] || "var(--text-muted)";

  return (
    <div className="panel" style={{ padding: 24 }}>
      <div className="eyebrow" style={{ marginBottom: 14 }}>step 02 — verdict</div>

      <div style={{ display: "flex", alignItems: "baseline", gap: 14, marginBottom: 6 }}>
        <span style={{ fontFamily: "var(--font-display)", fontWeight: 700, fontSize: "1.6rem", color }}>
          {result.verdict}
        </span>
        <span style={{ fontFamily: "var(--font-mono)", color: "var(--text-muted)" }}>
          {result.confidence}% risk score
        </span>
      </div>

      <div
        style={{
          height: 6,
          borderRadius: 4,
          background: "var(--hairline)",
          overflow: "hidden",
          marginBottom: 22,
        }}
      >
        <div style={{ width: `${result.confidence}%`, height: "100%", background: color }} />
      </div>

      <div className="eyebrow" style={{ marginBottom: 8 }}>findings</div>
      <ul style={{ margin: 0, paddingLeft: 18, lineHeight: 1.7 }}>
        {result.reasons.map((r, i) => (
          <li key={i} style={{ fontSize: "0.92rem" }}>
            {r}
          </li>
        ))}
      </ul>

      <div
        style={{
          display: "grid",
          gridTemplateColumns: "1fr 1fr",
          gap: 12,
          marginTop: 22,
          fontFamily: "var(--font-mono)",
          fontSize: "0.82rem",
        }}
      >
        <div className="hairline" style={{ borderRadius: 7, padding: 12 }}>
          <div className="eyebrow">ela score</div>
          <div>{result.ela_score}</div>
        </div>
        <div className="hairline" style={{ borderRadius: 7, padding: 12 }}>
          <div className="eyebrow">ocr read</div>
          <div style={{ wordBreak: "break-word" }}>{result.ocr_text || "no text detected"}</div>
        </div>
      </div>
    </div>
  );
}
