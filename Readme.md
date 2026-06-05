<h1 align="center">EAS 510 — Forensics Detective</h1>
<p align="center"><em>Scaling PDF provenance detection with binary-to-image ML classification</em></p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.9%2B-58A6FF?style=flat-square&logo=python&logoColor=white" alt="Python 3.9+" />
  <img src="https://img.shields.io/badge/scikit--learn-ML-7C3AED?style=flat-square&logo=scikitlearn&logoColor=white" alt="scikit-learn" />
  <img src="https://img.shields.io/badge/Course-EAS%20510%20Basics%20of%20AI-58A6FF?style=flat-square" alt="EAS 510" />
</p>

---

## Overview

This project tests whether PDF documents contain unique binary signatures that reveal how they were created. It scales the original "Forensics Detective — Hero or Zero?" assignment to a corpus of 5,000+ documents produced by seven distinct generators, then trains and evaluates four ML classifiers on binary-to-image representations of those files.

**Core idea:** convert each PDF to a raw-byte grayscale image (128×128), then classify the image to identify the originating software — no metadata, no text content, pure binary structure.

**Course:** EAS 510 Basics of AI — Assignment 2 (October 2025)

---

## How it works

```mermaid
flowchart LR
    A[Wikipedia articles] --> B[PDF generators]
    B --> C1[ReportLab]
    B --> C2[FPDF]
    B --> C3[LaTeX / XeLaTeX]
    B --> C4[Google Docs API]
    B --> C5[Word simulated]
    B --> C6[LibreOffice simulated]
    C1 & C2 & C3 & C4 & C5 & C6 --> D[Binary → 128×128 image]
    D --> E[SVM / SGD / RF / MLP]
    E --> F[Per-source precision & recall]
```

---

## Key results

Four classifiers were trained on 3,793 PDFs (70/30 train-test split, grid-search hyperparameter tuning).

| Model        | Overall Accuracy | Google Docs Precision | Python Precision | FPDF Precision | LaTeX Precision |
|:-------------|:----------------:|:---------------------:|:----------------:|:--------------:|:---------------:|
| SVM          | **63.1%**        | 91.5%                 | 57.7%            | 56.8%          | 56.7%           |
| MLP          | 55.2%            | 95.0%                 | 58.2%            | 56.1%          | 56.5%           |
| RandomForest | 54.7%            | **99.7%**             | 56.5%            | 51.1%          | 51.6%           |
| SGD          | 49.4%            | 99.0%                 | 55.4%            | 46.4%          | 52.5%           |

**Key finding:** genuine sources (Google Docs) achieve high precision (91–99%). Simulated Word and LibreOffice files score near-zero precision — they are forensically indistinguishable from the Python-generated PDFs they were copied from. The binary approach works for truly distinct generators but requires an authentic corpus for every targeted software version.

---

## Project structure

```
EAS_510_Forensics_Detective/
├── src/
│   ├── config.py              # Central configuration (paths, run mode, class labels)
│   ├── generate_data.py       # Wikipedia fetch + parallel PDF generation
│   ├── convert_images.py      # PDF → binary grayscale image conversion
│   └── download_arxiv_pdfs.py # Optional: fetch real arXiv PDFs
├── docs/
│   ├── Access_Request.md
│   ├── Google_setup.md        # Google Drive API OAuth setup
│   ├── OAuth_setup.md
│   └── MIT License
├── Research_Report.md         # Full methodology and results write-up
├── Setup.md                   # Environment setup guide
├── requirements.txt
└── Readme.md
```

> `run_pipeline.py`, `src/train_models.py`, and `src/final_analysis.py` are generated during the pipeline run and are not tracked in git (outputs go to `data/`, `images/`, `models/`, `results/`).

---

## Quick start

**Requirements:** Python 3.9+, and optionally `xelatex` (for LaTeX PDFs) and Google API credentials (for true Google Docs PDFs — falls back to simulation if absent).

```bash
# 1. Clone and install
git clone https://github.com/Gustav-Proxi/EAS_510_Forensics_Detective.git
cd EAS_510_Forensics_Detective
pip install -r requirements.txt

# 2. (Optional) install LaTeX — macOS
brew install --cask mactex

# 3. Set quick-test mode for a first run
#    Edit src/config.py → QUICK_TEST = True

# 4. Run the pipeline
python run_pipeline.py
```

For full-scale runs (`QUICK_TEST = False`) expect several hours of runtime and substantial disk usage (~6,000 articles × 7 sources). See `Setup.md` for Google Docs API setup and `docs/Google_setup.md` for OAuth details.

---

## Configuration

All paths, run-mode flags, and class labels live in `src/config.py`:

| Setting | Default | Description |
|:--------|:--------|:------------|
| `QUICK_TEST` | `False` | `True` runs 100 articles for verification |
| `NUM_ARTICLES_FULL_RUN` | `6000` | Articles fetched in full mode |
| `IMAGE_TARGET_SIZE` | `(128, 128)` | Pixel dimensions for binary image vectors |
| `MAX_IMAGES_PER_CLASS_FULL_RUN` | `1500` | Memory cap per class |

---

## License

MIT — see `docs/MIT License`.
