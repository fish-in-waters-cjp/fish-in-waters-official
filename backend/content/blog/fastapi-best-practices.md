---
id: fastapi-best-practices
title: FastAPI 開發最佳實踐
author: 混水摸魚團隊
published_at: 2024-02-01
category: backend
tags:
  - Python
  - FastAPI
  - Backend
  - API
is_published: true
excerpt: 分享 FastAPI 開發中的最佳實踐，包含專案架構、錯誤處理、測試等面向。
reading_time: 12
---

# FastAPI 開發最佳實踐

FastAPI 是一個現代化、高效能的 Python Web 框架。本文將分享在實際專案中累積的最佳實踐經驗。

## 專案架構

推薦的專案結構：

```
project/
├── app/
│   ├── api/          # API 路由
│   ├── models/       # Pydantic 模型
│   ├── services/     # 業務邏輯
│   ├── db/           # 資料庫相關
│   └── core/         # 核心設定
├── tests/            # 測試
└── main.py           # 應用程式進入點
```

## 依賴注入

善用 FastAPI 的依賴注入系統：

```python
from fastapi import Depends

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/users/{user_id}")
async def read_user(
    user_id: int,
    db: Session = Depends(get_db)
):
    return db.query(User).filter(User.id == user_id).first()
```

## 錯誤處理

建立統一的錯誤處理機制：

```python
from fastapi import HTTPException

class AppException(Exception):
    def __init__(self, status_code: int, detail: str):
        self.status_code = status_code
        self.detail = detail

@app.exception_handler(AppException)
async def app_exception_handler(request, exc):
    return JSONResponse(
        status_code=exc.status_code,
        content={"detail": exc.detail}
    )
```

## 資料驗證

充分利用 Pydantic 的驗證功能：

```python
from pydantic import BaseModel, Field, EmailStr

class UserCreate(BaseModel):
    email: EmailStr
    password: str = Field(..., min_length=8)
    age: int = Field(..., ge=0, le=150)

    class Config:
        json_schema_extra = {
            "example": {
                "email": "user@example.com",
                "password": "strongpassword",
                "age": 25
            }
        }
```

## 測試策略

使用 pytest 進行測試：

```python
from fastapi.testclient import TestClient

def test_create_user():
    response = client.post(
        "/users/",
        json={"email": "test@example.com", "password": "testpass123"}
    )
    assert response.status_code == 200
    assert response.json()["email"] == "test@example.com"
```

## 總結

遵循這些最佳實踐，可以幫助你建立更穩健、易維護的 FastAPI 應用程式。
