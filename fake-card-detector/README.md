# CardScope — Card Forgery Check

Full-stack app to flag tampered/forged credit card photos. Upload a card
image, it runs three forensic checks on it (no ML training required to get
this working) and gives back a verdict with the reasoning spelled out.

## How the detection actually works

There's no public dataset of real-vs-fake credit card images anywhere
(privacy + PCI reasons), so this isn't a "feed it millions of cards and it
magically knows" system. It's three independent, well-understood image
forensics techniques combined into one score:

1. **Error Level Analysis (ELA)** — resaves the image at a known JPEG
   quality and diffs it against the original. Spliced or retouched regions
   were already compressed once before being pasted in, so they light up
   differently. `app/services/ela_service.py`
2. **EXIF metadata forensics** — checks for missing metadata (common in
   screenshots/re-exports) and software tags left behind by Photoshop,
   GIMP, etc. `app/services/metadata_service.py`
3. **OCR + Luhn checksum** — reads the embossed number off the card with
   Tesseract and validates it against the Luhn algorithm (the same check
   every checkout form on the internet already runs). `app/services/ocr_service.py`,
   `app/services/luhn_service.py`

All three get combined into one verdict in `app/services/verdict_service.py`.

There's also a slot for a 4th signal — a CNN trained on ELA images
(`backend/ml/`). It's wired into the pipeline but stays inactive
(`predict_forgery_score` returns `None`) until you actually train it on a
dataset you build yourself. See `backend/ml/train_model.py` for how. The
app works completely fine without it; this is just an upgrade path.

This is a screening tool, not a courtroom-grade forensic system — false
positives/negatives are expected, especially on heavily compressed or
low-res photos.

## Architecture

```
fake-card-detector/
├── backend/                      FastAPI + MongoDB
│   ├── app/
│   │   ├── main.py               app entrypoint, CORS, routers
│   │   ├── config.py             env-based settings
│   │   ├── database.py           motor (async mongo) client
│   │   ├── models/                mongo document wrappers
│   │   │   ├── user.py
│   │   │   └── scan.py
│   │   ├── schemas/               pydantic request/response models
│   │   │   ├── user_schema.py
│   │   │   └── scan_schema.py
│   │   ├── auth/
│   │   │   ├── hashing.py        bcrypt hash/verify
│   │   │   ├── jwt_handler.py    JWT issue/decode
│   │   │   └── dependencies.py   get_current_user dependency
│   │   ├── routes/
│   │   │   ├── auth_routes.py    /auth/register /auth/login /auth/me
│   │   │   ├── scan_routes.py    /scan/check
│   │   │   └── history_routes.py /scan/history
│   │   ├── services/              the actual detection logic
│   │   │   ├── ela_service.py
│   │   │   ├── metadata_service.py
│   │   │   ├── ocr_service.py
│   │   │   ├── luhn_service.py
│   │   │   ├── cnn_service.py
│   │   │   └── verdict_service.py
│   │   └── utils/file_utils.py   upload validation/save/cleanup
│   ├── ml/                       optional CNN training pipeline
│   │   ├── model_arch.py
│   │   └── train_model.py
│   ├── uploads/                  temp storage, files deleted after each scan
│   ├── requirements.txt
│   ├── .env.example
│   └── run.py
│
└── frontend/                     React + TypeScript + Vite
    └── src/
        ├── api/axiosInstance.ts  JWT auto-attach, 401 auto-logout
        ├── context/AuthContext.tsx
        ├── components/
        │   ├── Navbar.tsx
        │   ├── ProtectedRoute.tsx
        │   ├── UploadCard.tsx    drag-drop + scan trigger
        │   ├── ResultCard.tsx    verdict + reasoning
        │   └── HistoryTable.tsx
        ├── pages/
        │   ├── Login.tsx
        │   ├── Register.tsx
        │   ├── Dashboard.tsx
        │   └── History.tsx
        ├── types/index.ts
        ├── App.tsx
        └── main.tsx
```

## Auth flow

Plain JWT, nothing fancy. Register/login return an access token, frontend
stores it in `localStorage`, axios interceptor attaches it as a Bearer
token on every request, and a response interceptor logs the user out on
401. Passwords are hashed with bcrypt via passlib — **note the
`bcrypt==4.0.1` pin in requirements.txt**, newer bcrypt (5.x) breaks
passlib's version check and throws on every hash call, this took a real
debugging session to catch.

## Database

MongoDB Atlas free tier (M0 — 512MB, plenty for this). Two collections:
`users` and `scans`. No ORM, just raw motor calls — simple enough that an
ODM would be overkill here.

Get a connection string: Atlas dashboard → Database → Connect → Drivers →
copy the string → paste into `backend/.env` as `MONGO_URI`. Whitelist your
IP (or `0.0.0.0/0` for dev) under Network Access.

## Running it locally

**Backend**
```
cd backend
python -m venv venv
venv\Scripts\activate        (Windows)
source venv/bin/activate     (Mac/Linux)

pip install -r requirements.txt
cp .env.example .env
```
Edit `.env` with your real `MONGO_URI` and a random `JWT_SECRET`, then:
```
python run.py
```
API comes up at `http://localhost:8000`, docs at `/docs`.

Tesseract needs to be installed separately for OCR to work:
- Windows: download from the UB-Mannheim tesseract installer
- Mac: `brew install tesseract`
- Linux: `sudo apt install tesseract-ocr`

**Frontend**
```
cd frontend
npm install
cp .env.example .env
npm run dev
```
Runs at `http://localhost:5173`.

## What's actually been tested

- Backend imports clean, all 9 routes register correctly
- Full register → login → wrong-password-rejected → duplicate-email-rejected
  → protected-route → upload-scan → history flow tested end to end against
  an in-memory mongo mock
- ELA + OCR + Luhn pipeline runs against a real test image with no errors
- Frontend: `tsc -b && vite build` passes clean, zero type errors
- CORS verified between the two dev servers
- Caught and fixed a real bcrypt/passlib version conflict before shipping

What's **not** included: a trained CNN (no dataset exists to train one on
without you collecting card images yourself — see `backend/ml/train_model.py`),
deployment configs, rate limiting, and email verification. Free-tier
deploy targets that'd work well: Render or Railway for the backend, Vercel
or Netlify for the frontend, both have generous free tiers that play nice
with this stack.
