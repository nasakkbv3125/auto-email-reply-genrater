import os
import pickle
import base64
from bs4 import BeautifulSoup
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

SCOPES = ['https://www.googleapis.com/auth/gmail.readonly']


# ==============================
# AUTHENTICATION
# ==============================
def get_service():
    creds = None

    # Load saved token
    if os.path.exists('token.pkl'):
        with open('token.pkl', 'rb') as token:
            creds = pickle.load(token)

    # If no token → login
    if not creds:
        flow = InstalledAppFlow.from_client_secrets_file(
            'credentials.json', SCOPES
        )
        creds = flow.run_local_server(port=0)

        # Save token
        with open('token.pkl', 'wb') as token:
            pickle.dump(creds, token)

    return build('gmail', 'v1', credentials=creds)


# ==============================
# FETCH EMAILS
# ==============================
def get_emails():
    service = get_service()

    results = service.users().messages().list(userId='me', maxResults=5).execute()
    messages = results.get('messages', [])

    emails = []

    for msg in messages:
        msg_data = service.users().messages().get(userId='me', id=msg['id']).execute()

        payload = msg_data.get('payload', {})
        parts = payload.get('parts', [])

        for part in parts:
            if part['mimeType'] in ['text/plain', 'text/html']:

                data = part['body'].get('data')

                if data:
                    # Decode email
                    raw = base64.urlsafe_b64decode(data).decode(errors='ignore')

                    # Clean HTML
                    soup = BeautifulSoup(raw, "html.parser")
                    clean_text = soup.get_text()

                    # Remove extra spaces
                    clean_text = ' '.join(clean_text.split())

                    emails.append(clean_text)

    return emails