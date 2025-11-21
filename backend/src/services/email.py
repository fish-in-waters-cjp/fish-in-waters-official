"""Email service for sending contact form submissions."""

import logging
from abc import ABC, abstractmethod
from functools import lru_cache

from ..config import get_settings
from ..models.contact import ContactSubmission

logger = logging.getLogger(__name__)
settings = get_settings()


class EmailService(ABC):
    """Abstract base class for email services."""

    @abstractmethod
    async def send_contact_email(self, submission: ContactSubmission) -> bool:
        """Send contact form submission via email.

        Args:
            submission: Contact form data

        Returns:
            True if email sent successfully, False otherwise
        """
        pass


class ConsoleEmailService(EmailService):
    """Development email service that logs to console."""

    async def send_contact_email(self, submission: ContactSubmission) -> bool:
        """Log contact form submission to console.

        Args:
            submission: Contact form data

        Returns:
            Always returns True
        """
        logger.info("=" * 60)
        logger.info("Contact Form Submission")
        logger.info("=" * 60)
        logger.info(f"Name: {submission.name}")
        logger.info(f"Email: {submission.email}")
        logger.info(f"Company: {submission.company or 'N/A'}")
        logger.info(f"Message:\n{submission.message}")
        logger.info("=" * 60)
        return True


class SMTPEmailService(EmailService):
    """Production email service using SMTP."""

    def __init__(self) -> None:
        """Initialize SMTP email service."""
        self.smtp_host = settings.smtp_host
        self.smtp_port = settings.smtp_port
        self.smtp_user = settings.smtp_user
        self.smtp_password = settings.smtp_password
        self.smtp_from = settings.smtp_from
        self.smtp_to = settings.smtp_to

    async def send_contact_email(self, submission: ContactSubmission) -> bool:
        """Send contact form submission via SMTP.

        Args:
            submission: Contact form data

        Returns:
            True if email sent successfully, False otherwise
        """
        try:
            import smtplib
            from email.mime.multipart import MIMEMultipart
            from email.mime.text import MIMEText

            # Create message
            msg = MIMEMultipart("alternative")
            msg["Subject"] = f"官網聯絡表單 - {submission.name}"
            msg["From"] = self.smtp_from
            msg["To"] = self.smtp_to
            msg["Reply-To"] = submission.email

            # Create plain text and HTML versions
            text = f"""
官網聯絡表單提交

姓名：{submission.name}
電子郵件：{submission.email}
公司：{submission.company or 'N/A'}

訊息內容：
{submission.message}
            """

            html = f"""
<html>
  <body style="font-family: Arial, sans-serif; line-height: 1.6; color: #333;">
    <h2 style="color: #0ea5e9;">官網聯絡表單提交</h2>
    <table style="width: 100%; max-width: 600px; border-collapse: collapse;">
      <tr>
        <td style="padding: 10px; font-weight: bold; background-color: #f3f4f6; width: 120px;">姓名：</td>
        <td style="padding: 10px; background-color: #f9fafb;">{submission.name}</td>
      </tr>
      <tr>
        <td style="padding: 10px; font-weight: bold; background-color: #f3f4f6;">電子郵件：</td>
        <td style="padding: 10px; background-color: #f9fafb;"><a href="mailto:{submission.email}">{submission.email}</a></td>
      </tr>
      <tr>
        <td style="padding: 10px; font-weight: bold; background-color: #f3f4f6;">公司：</td>
        <td style="padding: 10px; background-color: #f9fafb;">{submission.company or 'N/A'}</td>
      </tr>
    </table>
    <div style="margin-top: 20px;">
      <h3 style="color: #0ea5e9;">訊息內容：</h3>
      <div style="background-color: #f9fafb; padding: 15px; border-left: 4px solid #0ea5e9; white-space: pre-wrap;">
{submission.message}
      </div>
    </div>
  </body>
</html>
            """

            # Attach parts
            part1 = MIMEText(text, "plain", "utf-8")
            part2 = MIMEText(html, "html", "utf-8")
            msg.attach(part1)
            msg.attach(part2)

            # Send email
            with smtplib.SMTP(self.smtp_host, self.smtp_port) as server:
                server.starttls()
                if self.smtp_user and self.smtp_password:
                    server.login(self.smtp_user, self.smtp_password)
                server.send_message(msg)

            logger.info(f"Contact form email sent successfully from {submission.email}")
            return True

        except Exception as e:
            logger.error(f"Failed to send contact form email: {e}")
            return False


@lru_cache
def get_email_service() -> EmailService:
    """Get email service instance based on configuration.

    Returns:
        Email service instance
    """
    if settings.email_service == "smtp":
        return SMTPEmailService()
    else:
        return ConsoleEmailService()
