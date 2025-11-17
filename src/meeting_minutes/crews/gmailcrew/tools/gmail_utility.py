import os
import base64
from email.mime.text import MIMEText
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from email.message import EmailMessage

import markdown

GMAIL_API_AUTHORIZATION_SCOPES = ['https://www.googleapis.com/auth/gmail.compose']

EMAIL_HTML_DOCUMENT_TEMPLATE = """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
    </head>
    <body>
        {final_email_body}
    </body>
    </html>
"""

def establish_gmail_api_connection():
    """Establishes authenticated connection to Gmail API service.
        Returns:
        gmail_service: Authorized Gmail API service instance with full authentication.
    """
    # Get the directory where this script is located
    gmail_tools_directory = os.path.dirname(os.path.abspath(__file__))
    oauth_token_filepath = os.path.join(gmail_tools_directory, 'token.json')
    oauth_credentials_filepath = os.path.join(gmail_tools_directory, 'credentials.json')

    gmail_oauth_credentials = None
    # The file token.json stores the user's access and refresh tokens, and is
    # created automatically when the authorization flow completes for the first time.
    if os.path.exists(oauth_token_filepath):
        gmail_oauth_credentials = Credentials.from_authorized_user_file(oauth_token_filepath, GMAIL_API_AUTHORIZATION_SCOPES)
    # If there are no (valid) credentials available, let the user log in.
    if not gmail_oauth_credentials or not gmail_oauth_credentials.valid:
        if gmail_oauth_credentials and gmail_oauth_credentials.expired and gmail_oauth_credentials.refresh_token:
            gmail_oauth_credentials.refresh(Request())
        else:
            if not os.path.exists(oauth_credentials_filepath):
                raise FileNotFoundError(
                    f"credentials.json not found at {oauth_credentials_filepath}. "
                    "Please ensure you have downloaded your OAuth 2.0 credentials "
                    "from Google Cloud Console and placed them in the correct location."
                )
            
            oauth_authorization_flow = InstalledAppFlow.from_client_secrets_file(
                oauth_credentials_filepath, GMAIL_API_AUTHORIZATION_SCOPES)
            gmail_oauth_credentials = oauth_authorization_flow.run_local_server(port=0)
        # Save the credentials for the next run
        with open(oauth_token_filepath, 'w') as token_file:
            token_file.write(gmail_oauth_credentials.to_json())

    authenticated_gmail_service = build('gmail', 'v1', credentials=gmail_oauth_credentials)
    return authenticated_gmail_service

def construct_email_message_object(sender, to, subject, message_text):
    """Constructs a properly formatted email message object for Gmail API dispatch.
    
    Args:
    sender: Email address of the message sender.
    to: Email address of the message recipient.
    subject: The subject line of the email message.
    message_text: The text content of the email body.

    Returns:
        A dictionary containing base64url encoded email object ready for Gmail API transmission.
    """

    # Clean up escaped characters that might appear in the message text
    cleaned_message_text = message_text.replace("\\'", "'").replace('\\"', '"').replace('\\n', '\n')
    
    markdown_parser = markdown.Markdown(extensions=['tables', 'fenced_code', 'nl2br'])
    
    # Format the HTML content
    html_formatted_email_body = EMAIL_HTML_DOCUMENT_TEMPLATE.format(
        final_email_body=markdown_parser.convert(cleaned_message_text)
    )

    email_message_object = EmailMessage()
    html_email_content = html_formatted_email_body

    email_message_object['To'] = to
    email_message_object['From'] = sender
    email_message_object['Subject'] = subject
    email_message_object.add_header('Content-Type','text/html; charset=utf-8')
    email_message_object.set_payload(html_email_content, charset='utf-8')

    base64_encoded_email_message = base64.urlsafe_b64encode(email_message_object.as_bytes()).decode()
    
    # The API expects a dictionary with a 'raw' key containing the encoded message
    return {'raw': base64_encoded_email_message}

def generate_email_draft_in_gmail(service, user_id, message_body):
    """Generates and saves a draft email in Gmail drafts folder.

    Args:
    service: Authorized Gmail API service instance.
    user_id: User's email address. The special value "me"
             can be used to indicate the authenticated user.
    message_body: The complete body content of the draft email.

    Returns:
        The created draft object with draft ID.
    """
    try:
        created_draft_object = service.users().drafts().create(userId=user_id, body={'message': message_body}).execute()
        print(f'[DRAFT CREATION SUCCESS] Email draft generated successfully with unique identifier: {created_draft_object["id"]}')
        return created_draft_object
    except Exception as error:
        print(f'[DRAFT CREATION ERROR] An error occurred while generating email draft: {error}')
        return None

def dispatch_email_via_gmail_api(service, user_id, message_body):
    """Dispatches an email message through Gmail API service.

    Args:
    service: Authorized Gmail API service instance.
    user_id: User's email address. The special value "me"
             can be used to indicate the authenticated user.
    message_body: The complete message object to be dispatched.

    Returns:
        The dispatched message object with message ID.
    """
    try:
        dispatched_message_object = service.users().messages().send(userId=user_id, body=message_body).execute()
        print(f'[EMAIL DISPATCH SUCCESS] Email transmitted successfully with unique Message ID: {dispatched_message_object["id"]}')
        return dispatched_message_object
    except Exception as error:
        print(f'[EMAIL DISPATCH ERROR] An error occurred during email transmission: {error}')
        return None