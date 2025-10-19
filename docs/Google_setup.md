# Google Docs API — Automation Setup Guide

This guide describes the one-time setup required to allow a script to access your Google Drive and Google Docs so it can automatically generate PDFs.

## Prerequisites
- A Google account.
- Access to Google Cloud Console.
- Placeholders below assume your project root contains the script (e.g., `run_pipeline.py`).

## Steps

1. Create a Google Cloud project
    - Open the Google Cloud Console.
    - Create a new project (e.g., `Forensics Detective`).

2. Enable APIs
    - In the project: APIs & Services → Library.
    - Enable **Google Drive API**.
    - Enable **Google Docs API**.

3. Configure OAuth consent screen
    - APIs & Services → OAuth consent screen.
    - Choose **External**, click **Create**.
    - Fill required fields:
      - App name: `Forensics Detective Automation`
      - User support email: your email
      - Developer contact information: your email
    - Click **Save and Continue**.
    - On **Test users**, add your Google email (click **+ ADD USERS**).
    - Finish and return to the dashboard.

4. Create OAuth 2.0 credentials
    - APIs & Services → Credentials → **+ CREATE CREDENTIALS** → **OAuth client ID**.
    - Application type: **Desktop app**.
    - Click **Create**.

5. Download credentials
    - When the client is created, click **DOWNLOAD JSON**.
    - Rename the file to `credentials.json`.
    - Move `credentials.json` to your project root (the same folder as `run_pipeline.py`).

6. First run & authorization
    - Run `run_pipeline.py` for the first time.
    - A browser window will open asking you to authorize access — sign in with the same Google account you added as a test user.
    - After approval, the script will create `token.json` in your project directory to store credentials for future runs.

## Security notes
- Never commit secrets. Add these lines to your `.gitignore`:
  ```
  credentials.json
  token.json
  ```
- Keep `credentials.json` and `token.json` private and remove them from any shared repositories.

## Troubleshooting
- If authorization fails, confirm the OAuth consent test user matches the Google account you sign into.
- Ensure both Drive and Docs APIs are enabled for the selected project.

This completes the setup required for automated PDF generation from Google Docs.
