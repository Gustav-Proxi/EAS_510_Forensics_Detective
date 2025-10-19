# Environment Setup Guide

This guide details how to set up the necessary environment to run the Forensics Detective project.

## 1. Fork and Clone the Repository

- **Fork the Repository**: Create a fork of the original project repository to your own GitHub account.
- **Clone Your Fork**: Clone your forked repository to your local machine.

```bash
git clone https://github.com/<YourUsername>/ForensicsDetective.git
cd ForensicsDetective
```

## 2. Install Python Dependencies

This project requires Python 3.9+ and several packages. The simplest way to install them is by using the `requirements.txt` file.

```bash
pip install -r requirements.txt
```

## 3. Install System-Level Dependencies (Optional but Recommended)

For the most diverse dataset, you can install the following programs. If these are not found, the script will automatically simulate their output to ensure the pipeline always completes successfully.

### LaTeX

A LaTeX distribution is required to generate PDFs from `.tex` files. The script specifically looks for `xelatex`.

- **macOS (Recommended)**:
    ```bash
    brew install --cask mactex
    ```

- **Linux (Debian/Ubuntu)**:
    ```bash
    sudo apt-get update && sudo apt-get install texlive-full
    ```

- **Windows**: Install MiKTeX.

## 4. Google Docs API Setup (Optional but Recommended)

To enable true automation for Google Docs, follow the detailed instructions in `docs/GOOGLE_SETUP.md`. This involves a one-time setup to create API credentials. If you skip this, the Google Docs PDFs will be simulated.

## 5. Verify Installation

Run the master pipeline script in `QUICK_TEST` mode to ensure everything is working correctly.

1. Open `src/config.py` and ensure `QUICK_TEST = True`.
2. Run the pipeline from the project's root directory:

```bash
python run_pipeline.py
```

If the script completes without errors, your environment is set up correctly and you are ready to perform the full run by setting `QUICK_TEST = False`.