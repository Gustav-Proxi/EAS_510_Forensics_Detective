# Forensics Detective — Scaling the PDF Forensics Project

This project implements an automated, large-scale pipeline to test whether PDF documents contain unique binary signatures based on their creation method. It scales the original "Forensics Detective - Hero or Zero?" assignment to thousands of documents, multiple PDF sources, and multiple classifiers, producing a complete performance analysis.

## Features

- **Automated end-to-end pipeline**: Run the entire research process with a single command.
- **Large-scale data generation**: Fetches 5,000+ source articles from Wikipedia across diverse topics.
- **Multi-source PDF creation**:
    - Python / ReportLab (with injected complexity)
    - FPDF
    - LaTeX (via xelatex)
    - Google Docs (via Google Drive API)
    - Microsoft Word (simulated)
    - LibreOffice (simulated)
- **Efficient & parallelized**: Uses multiprocessing to speed up generation and image conversion.
- **Comprehensive ML analysis**: Trains and evaluates SVM, SGD, RandomForest, and MLP with hyperparameter tuning.
- **Robust reporting**: Generates accuracy, precision, recall, and confusion matrix visualizations.

## How to run

1. Setup your environment  
     Follow the instructions in `SETUP.md`.

2. Configure run mode  
     Edit `src/config.py` and set:
     ```py
     QUICK_TEST = True   # small ~10-article test (recommended first run)
     QUICK_TEST = False  # full-scale run (5,000+ articles; long runtime)
     ```

3. Execute the pipeline  
     From the project root:
     ```bash
     python run_pipeline.py
     ```
     The script cleans up, generates data, converts images, trains models, and runs the final analysis. Outputs are saved in `results/` and `models/`.

## Project structure

```
ForensicsDetective/
├── README.md                # Project overview and usage
├── RESEARCH_REPORT.md       # Research paper template
├── SETUP.md                 # Environment setup and installation guide
├── requirements.txt         # Python dependencies
├── .gitignore               # Git ignore rules
├── run_pipeline.py          # Master script to execute the entire pipeline
├── src/                     # Source code
│   ├── config.py            # Central configuration for all scripts
│   ├── generate_data.py     # Data generation and PDF creation
│   ├── convert_images.py    # PDF to image conversion
│   ├── train_models.py      # ML model training
│   └── final_analysis.py    # Final performance analysis and reporting
├── docs/                    # Additional documentation
│   ├── GOOGLE_SETUP.md      # Guide for Google API setup
│   └── ...
├── data/                    # (Generated) PDF datasets
├── images/                  # (Generated) binary image representations
├── models/                  # (Generated) trained machine learning models
└── results/                 # (Generated) reports and visualizations
```

## Notes

- Use `QUICK_TEST = True` for first runs to verify the pipeline.
- Full runs require several hours and substantial disk space.
- See `SETUP.md` and `docs/GOOGLE_SETUP.md` for dependency and API configuration details.
