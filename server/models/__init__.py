"""
数据模型
"""
from .request import ChatRequest, KnowledgeUploadRequest, OrderQueryRequest
from .response import ChatResponse, IntentResponse, ErrorResponse

__all__ = [
    "ChatRequest",
    "KnowledgeUploadRequest",
    "OrderQueryRequest",
    "ChatResponse",
    "IntentResponse",
    "ErrorResponse"
]