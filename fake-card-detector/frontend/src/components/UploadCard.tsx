import { useRef, useState } from "react";
import api from "../api/axiosInstance";
import { ScanResult } from "../types";

interface Props {
  onResult: (result: ScanResult) => void;
}

export default function UploadCard({ onResult }: Props) {
  const [preview, setPreview] = useState<string | null>(null);
  const [file, setFile] = useState<File | null>(null);
  const [scanning, setScanning] = useState(false);
  const [error, setError] = useState("");
  const [dragOver, setDragOver] = useState(false);
  const inputRef = useRef<HTMLInputElement>(null);

  function handleFile(f: File) {
    setFile(f);
    setError("");
    setPreview(URL.createObjectURL(f));
  }

  function onDrop(e: React.DragEvent) {
    e.preventDefault();
    setDragOver(false);
    const f = e.dataTransfer.files?.[0];
    if (f) handleFile(f);
  }

  async function runScan() {
    if (!file) return;
    setScanning(true);
    setError("");

    const formData = new FormData();
    formData.append("file", file);

    try {
      const res = await api.post<ScanResult>("/scan/check", formData, {
        headers: { "Content-Type": "multipart/form-data" },
      });
      onResult(res.data);
    } catch (err: any) {
      setError(err.response?.data?.detail || "scan failed, try a different image");
    } finally {
      setScanning(false);
    }
  }

  return (
    <div className="panel" style={{ padding: 24 }}>
      <div className="eyebrow" style={{ marginBottom: 14 }}>step 01 — upload card image</div>

      <div
        onDragOver={(e) => {
          e.preventDefault();
          setDragOver(true);
        }}
        onDragLeave={() => setDragOver(false)}
        onDrop={onDrop}
        onClick={() => inputRef.current?.click()}
        style={{
          position: "relative",
          overflow: "hidden",
          borderRadius: 10,
          border: `1px dashed ${dragOver ? "var(--scan)" : "var(--hairline)"}`,
          minHeight: 220,
          display: "flex",
          alignItems: "center",
          justifyContent: "center",
          cursor: "pointer",
          background: "var(--ink)",
        }}
      >
        {preview ? (
          <img src={preview} alt="uploaded card" style={{ width: "100%", height: 260, objectFit: "cover" }} />
        ) : (
          <div style={{ textAlign: "center", padding: 30 }}>
            <div style={{ fontFamily: "var(--font-display)", fontSize: "1rem", marginBottom: 6 }}>
              drop a card photo here
            </div>
            <div className="eyebrow">or click to browse — jpg, png, webp</div>
          </div>
        )}

        {scanning && (
          <div
            style={{
              position: "absolute",
              top: 0,
              left: 0,
              right: 0,
              height: 2,
              background: "var(--scan)",
              boxShadow: "0 0 12px var(--scan)",
              animation: "scanline 1.4s linear infinite",
            }}
          />
        )}
      </div>

      <input
        ref={inputRef}
        type="file"
        accept="image/jpeg,image/png,image/webp"
        style={{ display: "none" }}
        onChange={(e) => {
          const f = e.target.files?.[0];
          if (f) handleFile(f);
        }}
      />

      {error && <div className="error-text" style={{ marginTop: 12 }}>{error}</div>}

      <div style={{ display: "flex", gap: 10, marginTop: 18 }}>
        <button className="btn btn-primary" onClick={runScan} disabled={!file || scanning}>
          {scanning ? "analyzing..." : "run forgery check"}
        </button>
        {file && (
          <button
            className="btn"
            onClick={() => {
              setFile(null);
              setPreview(null);
            }}
            disabled={scanning}
          >
            clear
          </button>
        )}
      </div>

      <style>{`
        @keyframes scanline {
          0% { top: 0; }
          100% { top: 100%; }
        }
      `}</style>
    </div>
  );
}
