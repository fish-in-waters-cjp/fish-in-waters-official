"""Contact form models."""

from pydantic import BaseModel, EmailStr, Field


class ContactSubmission(BaseModel):
    """聯絡表單提交資料模型"""

    name: str = Field(..., min_length=1, max_length=100, description="姓名")
    email: EmailStr = Field(..., description="電子郵件")
    company: str | None = Field(None, max_length=100, description="公司名稱（選填）")
    message: str = Field(..., min_length=10, max_length=5000, description="需求描述")


class ContactSubmissionResponse(BaseModel):
    """聯絡表單回應"""

    success: bool
    message: str
