# OAuth 2.0 Setup

This project uses OAuth 2.0 to authenticate securely with the Google Drive and Google Docs APIs.

## Quick setup
1. Enable the Google Drive API and Google Docs API in the Google Cloud Console.
2. Configure the OAuth consent screen (application name, support email, and required scopes).
3. Create OAuth 2.0 credentials (Client ID and Client Secret). For local development prefer a "Desktop" or "Web" client with a loopback redirect URI (e.g., http://127.0.0.1:PORT/oauth2callback).
4. Download the credentials JSON and store it securely (or load client ID/secret from environment variables or a protected config file).
5. Request minimal scopes your app needs (examples):
    - https://www.googleapis.com/auth/drive.file
    - https://www.googleapis.com/auth/documents
6. Run the app, complete the browser-based authorization flow, and persist the access and refresh tokens securely for reuse.
7. Verify access by performing a simple API call (list Drive files or create/read a Google Doc).

For full, authoritative instructions and troubleshooting, follow the official Google API documentation for OAuth 2.0 and the Drive/Docs APIs.