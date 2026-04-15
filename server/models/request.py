"""
请求模型
"""
from pydantic import BaseModel, Field
from typing import List, Optional, Dict
from enum import Enum


class ChatRequest(BaseModel):
    """聊天请求"""
    query: str = Field(..., description="用户问题", min_length=1, max_length=1000)
    user_id: str = Field(..., description="用户ID")
    session_id: str = Field(default="default", description="会话ID")
    history: Optional[List[Dict]] = Field(default=None, description="聊天历史")


class KnowledgeUploadRequest(BaseModel):
    """知识上传请求"""
    category: str = Field(..., description="知识分类")
    title: str = Field(..., description="知识标题")
    content: str = Field(..., description="知识内容")
    keywords: str = Field(..., description="关键词")
    industry: str = Field(default="all", description="适用行业")
    priority: int = Field(default=0, description="优先级")


class OrderQueryRequest(BaseModel):
    """订单查询请求"""
    order_no: Optional[str] = Field(None, description="订单号")
    phone: Optional[str] = Field(None, description="手机号")


class ProductSearchRequest(BaseModel):
    """产品搜索请求"""
    keyword: Optional[str] = Field(None, description="搜索关键词")
    category: Optional[str] = Field(None, description="产品分类")
    limit: int = Field(default=10, description="返回数量", ge=1, le=50)


class TicketCreateRequest(BaseModel):
    """工单创建请求"""
    user_id: int = Field(..., description="用户ID")
    ticket_type: str = Field(..., description="工单类型")
    title: str = Field(..., description="工单标题")
    description: str = Field(..., description="问题描述")
    priority: str = Field(default="medium", description="优先级")
    order_id: Optional[int] = Field(None, description="关联订单ID")


class FileType(str, Enum):
    """文件类型"""
    PDF = "pdf"
    DOCX = "docx"
    TXT = "txt"
    HTML = "html"


class DocumentUploadRequest(BaseModel):
    """文档上传请求"""
    category: str = Field(..., description="文档分类")
    industry: str = Field(default="all", description="适用行业")
    title: Optional[str] = Field(None, description="文档标题")