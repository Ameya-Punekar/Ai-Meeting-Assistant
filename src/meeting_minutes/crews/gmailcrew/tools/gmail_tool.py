from typing import Type

from pydantic import BaseModel, Field

from crewai.tools import BaseTool
from .gmail_utility import establish_gmail_api_connection, dispatch_email_via_gmail_api, construct_email_message_object

class GmailEmailDispatchToolInput(BaseModel):
    """Input schema for GmailEmailDispatchTool - defines the email content structure."""

    body: str = Field(..., description="The complete body content of the email message to be dispatched via Gmail API.")


class GmailEmailDispatchTool(BaseTool):
    name: str = "GmailEmailDispatchTool"
    description: str = ("Automated email dispatch tool that leverages Gmail API to send professionally formatted meeting documentation and reports. This tool authenticates with Gmail, constructs properly formatted email messages, and dispatches them to specified recipients.")
    args_schema: Type[BaseModel] = GmailEmailDispatchToolInput

    def _run(self, body: str) -> str:
        try:
            import os
            print("[EMAIL TOOL INITIATED] Preparing to dispatch email via Gmail API authentication")
            gmail_api_service = establish_gmail_api_connection()

            email_sender_address = os.getenv("GMAIL_SENDER_EMAIL", "your-email@gmail.com")
            email_recipient_address = os.getenv("GMAIL_RECIPIENT_EMAIL", "recipient@gmail.com")
            email_subject_line = "Meeting Minutes"
            email_message_content = body

            print(f"[EMAIL CONSTRUCTION] Building email message structure from {email_sender_address} to {email_recipient_address} with subject: {email_subject_line}")
            constructed_email_message = construct_email_message_object(email_sender_address, email_recipient_address, email_subject_line, email_message_content)
            
            print("[EMAIL DISPATCH] Transmitting email message through Gmail API service")
            dispatch_operation_result = dispatch_email_via_gmail_api(gmail_api_service, "me", constructed_email_message)

            if dispatch_operation_result:
                return "Email Sent Successfully - Message dispatched to recipient via Gmail API"
            else:
                return "Failed to send email - Email dispatch operation returned no result"
        except Exception as e:
            return f"An error occurred during email dispatch operation: {e}"
