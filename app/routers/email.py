"""
FastAPI router for email operations.

This module defines the REST API endpoints for the email service,
providing HTTP access to the email sending functionality.
"""

from fastapi import APIRouter, Depends, status, HTTPException
from app.schemas.email import SendEmailRequest, SendEmailResponse
from app.services.interfaces import IEmailService
from app.services.email import get_email_service


email_router = APIRouter(
    tags=["Email"],
    prefix="/email",
    responses={
        200: {"description": "Email sent successfully"},
        400: {"description": "Invalid request data"},
        500: {"description": "Internal server error during email sending"},
    },
)


@email_router.post(
    "/send",
    response_model=SendEmailResponse,
    status_code=status.HTTP_200_OK,
    summary="Send an email to a user",
    description="""
    Send an email to the specified recipient with optional CC and BCC recipients.
    
    This endpoint provides email sending functionality with support for:
    - Plain text and HTML email content
    - CC and BCC recipients
    - Custom sender email address
    - Email validation and error handling
    
    The system validates the email addresses and sends the email using
    the configured SMTP provider.
    """,
    response_description="Result of the email sending operation",
    responses={
        200: {
            "description": "Email sent successfully",
            "content": {
                "application/json": {
                    "example": {
                        "success": True,
                        "message": "Email sent successfully",
                        "message_id": "msg_123456789"
                    }
                }
            }
        },
        400: {
            "description": "Invalid request - missing or invalid email data",
            "content": {
                "application/json": {
                    "example": {
                        "detail": "Invalid email address format"
                    }
                }
            }
        },
        500: {
            "description": "Internal server error during email sending process",
            "content": {
                "application/json": {
                    "example": {
                        "detail": "An error occurred while sending the email"
                    }
                }
            }
        }
    }
)
async def send_email(
    request: SendEmailRequest, 
    email_service: IEmailService = Depends(get_email_service)
) -> SendEmailResponse:
    """
    Send an email to the specified recipient.
    
    This endpoint processes an email request and sends the email using
    the configured SMTP provider with proper validation and error handling.
    
    The email sending process involves:
    1. Validation of email addresses and content
    2. Email formatting and preparation
    3. SMTP delivery through the configured provider
    4. Response with success status and message ID
    
    Args:
        request (SendEmailRequest): Request containing email details
        email_service (IEmailService): Injected service for email operations
        
    Returns:
        SendEmailResponse: Response containing the result of the email sending
        
    Raises:
        HTTPException: If there's an error during the email sending process
        
    Example:
        Request:
        ```json
        {
            "to_email": "user@example.com",
            "subject": "Welcome to our service!",
            "body": "Thank you for joining us. We're excited to have you on board!",
            "is_html": false
        }
        ```
        
        Response:
        ```json
        {
            "success": true,
            "message": "Email sent successfully",
            "message_id": "msg_123456789"
        }
        ```
    """
    try:
        result = await email_service.send_email(request)    
        return result
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"An error occurred while sending the email: {str(e)}"
        )
