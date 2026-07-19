import { useState } from "react";
import UploadCard from "../components/UploadCard";
import ResultCard from "../components/ResultCard";
import { ScanResult } from "../types";

export default function Dashboard() {
  const [result, setResult] = useState<ScanResult | null>(null);

  return (
    <div style={{ maxWidth: 960, margin: "0 auto", padding: "40px 20px" }}>
      <div className="eyebrow" style={{ marginBottom: 8 }}>card forgery lab</div>
      <h1 style={{ fontFamily: "var(--font-display)", fontSize: "2rem", marginTop: 0, marginBottom: 28 }}>
        Run a forgery check
      </h1>

      <div style={{ display: "grid", gridTemplateColumns: result ? "1fr 1fr" : "1fr", gap: 20 }}>
        <UploadCard onResult={setResult} />
        {result && <ResultCard result={result} />}
      </div>

      <p style={{ color: "var(--text-muted)", fontSize: "0.85rem", marginTop: 28, maxWidth: 600 }}>
        this check combines error level analysis, exif metadata forensics, and ocr/checksum
        validation on the uploaded image. it's a screening signal, not a legal determination —
        always confirm flagged cards through your normal verification process.
      </p>
    </div>
  );
}
