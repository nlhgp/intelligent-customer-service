"""
响应模型
"""
from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any


class ChatResponse(BaseModel):
    """聊天响应"""
    response: str = Field(..., description="AI回答")
    intent: Optional[str] = Field(None, description="意图类型")
    confidence: Optional[float] = Field(None, description="置信度")
    sources: Optional[List[str]] = Field(default=None, description="参考来源")


class IntentResponse(BaseModel):
    """意图识别响应"""
    intent: str = Field(..., description="意图类型")
    confidence: float = Field(..., description="置信度")
    entities: Dict[str, Any] = Field(default_factory=dict, description="提取的实体")


class ErrorResponse(BaseModel):
    """错误响应"""
    error: str = Field(..., description="错误信息")
    detail: Optional[str] = Field(None, description="详细错误信息")


class OrderResponse(BaseModel):
    """订单响应"""
    order_no: str = Field(..., description="订单号")
    status: str = Field(..., description="订单状态")
    total_amount: float = Field(..., description="总金额")
    product_name: Optional[str] = Field(None, description="产品名称")
    order_time: str = Field(..., description="下单时间")
    tracking_number: Optional[str] = Field(None, description="物流单号")


class ProductResponse(BaseModel):
    """产品响应"""
    id: int = Field(..., description="产品ID")
    product_code: str = Field(..., description="产品编号")
    name: str = Field(..., description="产品名称")
    category: str = Field(..., description="产品分类")
    price: float = Field(..., description="价格")
    description: Optional[str] = Field(None, description="产品描述")
    stock_quantity: int = Field(..., description="库存数量")


class TicketResponse(BaseModel):
    """工单响应"""
    ticket_no: str = Field(..., description="工单号")
    type: str = Field(..., description="工单类型")
    title: str = Field(..., description="工单标题")
    status: str = Field(..., description="工单状态")
    created_at: str = Field(..., description="创建时间")


class HealthResponse(BaseModel):
    """健康检查响应"""
    status: str = Field(..., description="服务状态")
    version: str = Field(..., description="版本号")
    database: Dict[str, bool] = Field(..., description="数据库连接状态")


class KnowledgeStatsResponse(BaseModel):
    """知识库统计响应"""
    total_documents: int = Field(..., description="总文档数")
    total_chunks: int = Field(..., description="总分块数")
    embedding_model: str = Field(..., description="嵌入模型")