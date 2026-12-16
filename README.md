# ClassAiFy

An AI-powered classroom attendance system built with **Streamlit**, **facial recognition**, **voice biometrics**, and **Supabase**.

- **Live App:** https://classaify-main.streamlit.app/
- **Landing Page Repo:** https://github.com/ConquiMomo/classAIfy-landing-page

---

## Features

### Teacher Portal
- **Authentication:** Secure teacher registration and login backed by `bcrypt` password hashing.
- **Subject Management:** Create subjects (`subject_code`, `name`, `section`) and view enrolled student & session counts.
- **QR & Link Sharing:** Generate shareable join links (`?join-code=<code>`) and QR codes (`segno`) for instant student enrollment.
- **FaceID Attendance:** Capture camera snapshots or upload multiple classroom photos, detect faces (`dlib` 128-D embeddings), classify enrolled students with a balanced linear `SVC` (`scikit-learn`), review results, and confirm to save.
- **Voice ID Attendance:** Record sequential classroom audio (`"I am present"`), split speech segments with `librosa`, extract speaker embeddings with `resemblyzer`, match against enrolled students via cosine similarity, and confirm to save.
- **Attendance Records:** View aggregated attendance sessions (`Time`, `Subject`, `Subject Code`, `Attendance Stats`).

### Student Portal
- **FaceID Login & Registration:** Log in directly via webcam FaceID, or register a new student profile with face capture and optional voice enrollment.
- **Instant Enrollment:** Enroll via a teacher's subject code or auto-enroll directly from a shared QR/URL (`?join-code=<code>`).
- **Student Dashboard:** Track `Total` classes vs. `Attended` classes per enrolled subject, or unenroll from courses.

---

## Tech Stack

- **Frontend / App Framework:** Streamlit
- **Computer Vision:** `dlib-bin`, `face_recognition_models`, `scikit-learn` (`SVC`), `Pillow`, `numpy`
- **Voice Biometrics:** `resemblyzer`, `librosa`
- **Database & Persistence:** `supabase` (PostgreSQL)
- **Auth & Utilities:** `bcrypt`, `segno`, `pandas`

---

## Project Structure

```text
snapclass/
├── app.py                              # Entry point & role/auto-enroll routing
├── requirements.txt                    # Python dependencies
├── .streamlit/
│   ├── config.toml                     # Enforces light theme
│   └── secrets.toml                    # Local Supabase credentials (gitignored)
└── src/
    ├── components/
    │   ├── dialog_add_photo.py         # Camera/upload dialog for class photos
    │   ├── dialog_attendance_results.py# Review & confirm attendance modal
    │   ├── dialog_auto_enroll.py       # Auto-enroll modal for ?join-code= links
    │   ├── dialog_create_subject.py    # New subject creation modal
    │   ├── dialog_enroll.py            # Manual subject-code enrollment modal
    │   ├── dialog_share_subject.py     # Share link & QR code generator modal
    │   ├── dialog_voice_attendance.py  # Sequential voice attendance modal
    │   ├── footer.py                   # Home & dashboard footers
    │   ├── header.py                   # ClassAiFy headers
    │   └── subject_card.py             # Reusable subject summary card
    ├── database/
    │   ├── config.py                   # Supabase client initialization
    │   └── db.py                       # Auth, student, subject & attendance queries
    ├── pipelines/
    │   ├── face_pipeline.py            # dlib face embeddings + SVC classifier
    │   └── voice_pipeline.py           # Resemblyzer voice embeddings + segmentation
    ├── screens/
    │   ├── home_screen.py              # Student / Teacher portal selector
    │   ├── student_screen.py           # Student FaceID login, signup & dashboard
    │   └── teacher_screen.py           # Teacher auth, attendance, subjects & logs
    └── ui/
        └── base_layout.py              # Custom CSS & typography (PT Serif / Inter)
```

---

## Local Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/ConquiMomo/ClassAiFy.git
   cd ClassAiFy
   ```

2. **Create and activate a virtual environment**
   ```bash
   python -m venv .venv
   # Windows (PowerShell)
   .\.venv\Scripts\Activate.ps1
   # macOS / Linux
   source .venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure Supabase secrets**
   Create `.streamlit/secrets.toml` (never commit this file):
   ```toml
   SUPABASE_URL = "your-supabase-project-url"
   SUPABASE_KEY = "your-supabase-anon-or-service-key"
   ```

   Expected Supabase tables: `teachers`, `students`, `subjects`, `subject_students`, and `attendance_logs`.

5. **Run the app**
   ```bash
   streamlit run app.py
   ```
