"""
Pydantic schemas for email operations.

This module defines the request and response models for the email service,
used to send emails to users in the application.
"""

from pydantic import BaseModel, Field, EmailStr
from typing import Optional, List


class SendEmailRequest(BaseModel):
    """
    Request schema for sending email operation.

    This schema represents the input data required to send an email
    to a user with optional CC and BCC recipients.
    """

    to_email: EmailStr = Field(..., description="Recipient email address")
    subject: str = Field(..., min_length=1, max_length=200, description="Email subject line")
    body: str = Field(..., min_length=1, description="Email body content")
    from_email: Optional[EmailStr] = Field(None, description="Sender email address (optional)")
    cc_emails: Optional[List[EmailStr]] = Field(None, description="List of CC email addresses")
    bcc_emails: Optional[List[EmailStr]] = Field(None, description="List of BCC email addresses")
    is_html: bool = Field(False, description="Whether the body content is HTML")

    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "to_email": "user@example.com",
                    "subject": "Welcome to our service!",
                    "body": "Thank you for joining us. We're excited to have you on board!",
                    "is_html": False
                },
                {
                    "to_email": "customer@company.com",
                    "subject": "Your order confirmation",
                    "body": "<h1>Order Confirmed!</h1><p>Your order #12345 has been confirmed.</p>",
                    "cc_emails": ["manager@company.com"],
                    "is_html": True
                },
                {
                    "to_email": "team@startup.com",
                    "subject": "Weekly Report",
                    "body": "Here's your weekly performance report...",
                    "bcc_emails": ["admin@startup.com"],
                    "is_html": False
                }
            ]
        }
    }


class SendEmailResponse(BaseModel):
    """
    Response schema for sending email operation.

    This schema represents the output data containing the result
    of the email sending operation.
    """

    success: bool = Field(..., description="Whether the email was sent successfully")
    message: str = Field(..., description="Status message describing the result")
    message_id: Optional[str] = Field(None, description="Unique identifier for the sent email")

    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "success": True,
                    "message": "Email sent successfully",
                    "message_id": "msg_123456789"
                },
                {
                    "success": False,
                    "message": "Failed to send email: Invalid recipient address",
                    "message_id": None
                },
                {
                    "success": True,
                    "message": "Email queued for delivery",
                    "message_id": "msg_987654321"
                }
            ]
        }
    }
