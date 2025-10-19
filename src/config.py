# =============================================================================
# CENTRAL CONFIGURATION FILE
# =============================================================================
# This file has been updated to include LaTeX as a new source and the
# necessary settings for the Google Docs API automation.
# =============================================================================

import os

# --- RUN MODE ---
QUICK_TEST = False  # Set to True for quick tests with fewer articles

# --- DIRECTORY CONFIGURATION ---
BASE_DIR = '.'
DATA_DIR = '/Users/vaishak/Downloads/Basicsofai/data'
SOURCE_CONTENT_DIR = os.path.join(DATA_DIR, 'source_documents')
PYTHON_PDF_DIR = os.path.join(DATA_DIR, 'python_pdfs')
WORD_PDF_DIR = os.path.join(DATA_DIR, 'word_pdfs')
GDOCS_PDF_DIR = os.path.join(DATA_DIR, 'google_docs_pdfs')
FOURTH_SOURCE_PDF_DIR = os.path.join(DATA_DIR, 'fourth_source_pdfs')
FPDF_PDF_DIR = os.path.join(DATA_DIR, 'fpdf_pdfs')

# NEW: Path for arXiv PDFs
ARXIV_PDF_DIR = os.path.join(DATA_DIR, 'arxiv_pdfs')

# ADDED: Path for the new LaTeX source
LATEX_PDF_DIR = os.path.join(DATA_DIR, 'latex_pdfs')

IMAGE_DIR = os.path.join(BASE_DIR, 'images')
RESULTS_DIR = os.path.join(BASE_DIR, 'results')
MODELS_DIR = os.path.join(BASE_DIR, 'models')

# --- DATA GENERATION CONFIGURATION ---
NUM_ARTICLES_FULL_RUN = 6000
NUM_ARTICLES_QUICK_TEST = 100

# --- GOOGLE API CONFIGURATION ---
# These are the permissions the script will ask for.
GOOGLE_API_SCOPES = ['https://www.googleapis.com/auth/drive']

# --- IMAGE CONVERSION CONFIGURATION ---
BINARY_IMAGE_WIDTH = 512

# --- CLASSIFICATION CONFIGURATION ---
LABEL_MAP = {
    'word_pdfs': 0,
    'google_docs_pdfs': 1,
    'python_pdfs': 2,
    'fourth_source_pdfs': 3,
    'fpdf_pdfs': 4,
    'latex_pdfs': 5,  # ADDED: Label for the LaTeX source
    'arxiv_pdfs': 6    # NEW: Label for arXiv PDF source
}

ALL_CLASS_NAMES = ['Word', 'Google Docs', 'Python', 'LibreOffice', 'FPDF', 'LaTeX', 'ArXiv']

# MEMORY OPTIMIZATION
IMAGE_TARGET_SIZE = (128, 128)
MAX_IMAGES_PER_CLASS_FULL_RUN = 1500

