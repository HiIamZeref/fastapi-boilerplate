"""
Email client provider for sending emails.

This module provides an email client implementation using SMTP protocol,
supporting various email providers and configurations for sending emails
to users in the application.
"""

import smtplib
import ssl
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from typing import Optional, List
from functools import lru_cache
from app.settings import get_settings


class EmailClientProvider:
    """
    Email client provider for sending emails via SMTP.

    This provider handles the configuration and sending of emails using
    SMTP protocol, supporting various email providers with authentication
    and security features.

    Attributes:
        smtp_server (str): SMTP server hostname
        smtp_port (int): SMTP server port
        username (str): Email username for authentication
        password (str): Email password for authentication
        use_tls (bool): Whether to use TLS encryption
    """

    def __init__(
        self,
        smtp_server: str,
        smtp_port: int,
        username: str,
        password: str,
        use_tls: bool = True,
    ):
        """
        Initialize the email client provider.

        Args:
            smtp_server (str): SMTP server hostname (e.g., 'smtp.gmail.com')
            smtp_port (int): SMTP server port (e.g., 587 for TLS, 465 for SSL)
            username (str): Email username for authentication
            password (str): Email password for authentication
            use_tls (bool): Whether to use TLS encryption (default: True)
        """
        self.smtp_server = smtp_server
        self.smtp_port = smtp_port
        self.username = username
        self.password = password
        self.use_tls = use_tls

    def send_email(
        self,
        to_email: str,
        subject: str,
        body: str,
        from_email: Optional[str] = None,
        cc_emails: Optional[List[str]] = None,
        bcc_emails: Optional[List[str]] = None,
        is_html: bool = False,
    ) -> bool:
        """
        Send an email to the specified recipient.

        This method creates and sends an email using SMTP protocol with
        proper authentication and security measures.

        Args:
            to_email (str): Recipient email address
            subject (str): Email subject line
            body (str): Email body content
            from_email (str, optional): Sender email address. If None, uses username
            cc_emails (List[str], optional): List of CC email addresses
            bcc_emails (List[str], optional): List of BCC email addresses
            is_html (bool): Whether the body content is HTML (default: False)

        Returns:
            bool: True if email was sent successfully, False otherwise

        Raises:
            Exception: If there's an error during email sending process

        Example:
            >>> provider = EmailClientProvider(
            ...     smtp_server="smtp.gmail.com",
            ...     smtp_port=587,
            ...     username="user@gmail.com",
            ...     password="app_password"
            ... )
            >>> success = provider.send_email(
            ...     to_email="recipient@example.com",
            ...     subject="Test Email",
            ...     body="This is a test email"
            ... )
            >>> print(success)  # True
        """
        try:
            # Use username as from_email if not provided
            sender_email = from_email or self.username

            # Create message
            message = MIMEMultipart("alternative")
            message["Subject"] = subject
            message["From"] = sender_email
            message["To"] = to_email

            # Add CC and BCC if provided
            if cc_emails:
                message["Cc"] = ", ".join(cc_emails)
            if bcc_emails:
                message["Bcc"] = ", ".join(bcc_emails)

            # Create body content
            if is_html:
                text_part = MIMEText(body, "html")
            else:
                text_part = MIMEText(body, "plain")

            message.attach(text_part)

            # Create SMTP session
            if self.use_tls:
                # Use TLS
                context = ssl.create_default_context()
                server = smtplib.SMTP(self.smtp_server, self.smtp_port)
                server.starttls(context=context)
            else:
                # Use SSL
                context = ssl.create_default_context()
                server = smtplib.SMTP_SSL(self.smtp_server, self.smtp_port, context=context)

            # Login and send email
            server.login(self.username, self.password)

            # Prepare recipient list
            recipients = [to_email]
            if cc_emails:
                recipients.extend(cc_emails)
            if bcc_emails:
                recipients.extend(bcc_emails)

            # Send email
            text = message.as_string()
            server.sendmail(sender_email, recipients, text)
            server.quit()

            return True

        except Exception as e:
            raise Exception(f"Failed to send email: {str(e)}")


@lru_cache()
def get_email_client_provider() -> EmailClientProvider:
    """
    Factory function to get the email client provider.

    This function creates and returns a configured EmailClientProvider instance
    using settings from the application configuration.

    Returns:
        EmailClientProvider: Configured email client provider instance

    Example:
        >>> provider = get_email_client_provider()
        >>> success = provider.send_email(
        ...     to_email="user@example.com",
        ...     subject="Welcome",
        ...     body="Welcome to our service!"
        ... )
    """
    settings = get_settings()
    
    return EmailClientProvider(
        smtp_server=settings.SMTP_SERVER,
        smtp_port=settings.SMTP_PORT,
        username=settings.SMTP_USERNAME,
        password=settings.SMTP_PASSWORD,
        use_tls=settings.SMTP_USE_TLS,
    )
