export interface User {
  id: string;
  name: string;
  email: string;
}

export type Verdict = "Likely Authentic" | "Suspicious" | "Likely Forged";

export interface ScanResult {
  id: string;
  verdict: Verdict;
  confidence: number;
  reasons: string[];
  ela_score: number;
  metadata_flags: string[];
  ocr_text: string;
  original_filename: string;
  created_at: string;
}
