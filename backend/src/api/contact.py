"""Contact form API endpoints."""

import logging

from fastapi import APIRouter, Depends, HTTPException

from ..models.contact import ContactSubmission, ContactSubmissionResponse
from ..services.email import EmailService, get_email_service

logger = logging.getLogger(__name__)
router = APIRouter(tags=["contact"])


@router.post("/contact", response_model=ContactSubmissionResponse)
async def submit_contact_form(
    submission: ContactSubmission,
    email_service: EmailService = Depends(get_email_service),
) -> ContactSubmissionResponse:
    """Submit contact form.

    Args:
        submission: Contact form data
        email_service: Email service dependency

    Returns:
        Contact submission response

    Raises:
        HTTPException: 500 if email sending fails
    """
    try:
        # Send email
        success = await email_service.send_contact_email(submission)

        if not success:
            raise HTTPException(
                status_code=500,
                detail="Failed to send contact form email. Please try again later.",
            )

        return ContactSubmissionResponse(
            success=True,
            message="感謝您的聯絡！我們會盡快回覆您。",
        )

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error processing contact form: {e}")
        raise HTTPException(
            status_code=500,
            detail="處理聯絡表單時發生錯誤，請稍後再試。",
        ) from e
