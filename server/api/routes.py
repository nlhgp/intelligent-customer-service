"""
FastAPI路由
"""
from fastapi import APIRouter, HTTPException, UploadFile, File, Form
from fastapi.responses import StreamingResponse
from typing import Optional, AsyncGenerator
from loguru import logger
from models.request import (
    ChatRequest, KnowledgeUploadRequest, OrderQueryRequest,
    ProductSearchRequest, TicketCreateRequest
)
from models.response import (
    ChatResponse, IntentResponse, ErrorResponse,
    OrderResponse, ProductResponse, TicketResponse,
    HealthResponse, KnowledgeStatsResponse
)
from agent.task_orchestrator import task_orchestrator
from services.order_service import order_service
from services.product_service import product_service
from services.after_sales_service import after_sales_service
from rag.vector_store import vector_store
from rag.document_manager import document_manager
from database.mysql_client import mysql_client
from database.chroma_client import chroma_client
from config import settings

router = APIRouter()


@router.get("/health", response_model=HealthResponse)
async def health_check():
    """健康检查"""
    mysql_connected = mysql_client.connection is not None
    chroma_connected = chroma_client.client is not None

    return HealthResponse(
        status="healthy" if mysql_connected and chroma_connected else "unhealthy",
        version=settings.app_version,
        database={
            "mysql": mysql_connected,
            "chroma": chroma_connected
        }
    )


@router.post("/api/chat")
async def chat(request: ChatRequest):
    """
    聊天接口（流式响应）

    Args:
        request: 聊天请求

    Returns:
        流式响应
    """
    async def generate_response() -> AsyncGenerator[str, None]:
        try:
            full_response = ""
            intent = None
            confidence = None
            sources = []

            async for chunk in task_orchestrator.process(
                query=request.query,
                user_id=request.user_id,
                session_id=request.session_id,
                chat_history=request.history
            ):
                if chunk['type'] == 'intent':
                    intent = chunk['intent']
                    confidence = chunk['confidence']
                elif chunk['type'] == 'sources':
                    sources = chunk['sources']
                elif chunk['type'] == 'response':
                    full_response += chunk['content']
                    yield chunk['content']
                elif chunk['type'] == 'error':
                    yield chunk['message']

            logger.info(f"用户 {request.user_id} 请求完成，意图: {intent}")

        except Exception as e:
            logger.error(f"聊天处理失败: {e}")
            yield "抱歉，处理您的请求时出现错误，请稍后再试。"

    return StreamingResponse(
        generate_response(),
        media_type="text/plain",
        headers={"Cache-Control": "no-cache"}
    )


@router.post("/api/chat/intent", response_model=IntentResponse)
async def classify_intent(query: str):
    """
    意图识别接口

    Args:
        query: 用户问题

    Returns:
        意图识别结果
    """
    try:
        from agent.intent_classifier import intent_classifier
        result = intent_classifier.classify(query)
        return IntentResponse(**result)
    except Exception as e:
        logger.error(f"意图识别失败: {e}")
        raise HTTPException(status_code=500, detail="意图识别失败")


@router.post("/api/knowledge/add")
async def add_knowledge(request: KnowledgeUploadRequest):
    """
    添加知识

    Args:
        request: 知识上传请求

    Returns:
        添加结果
    """
    try:
        affected_rows = mysql_client.add_knowledge(
            category=request.category,
            title=request.title,
            content=request.content,
            keywords=request.keywords,
            industry=request.industry,
            priority=request.priority,
            created_by=1
        )

        if affected_rows > 0:
            return {"success": True, "message": "知识添加成功"}
        else:
            raise HTTPException(status_code=500, detail="知识添加失败")

    except Exception as e:
        logger.error(f"添加知识失败: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/api/knowledge/upload")
async def upload_document(
    file: UploadFile = File(...),
    category: str = Form(...),
    industry: str = Form(default="all"),
    title: Optional[str] = Form(None)
):
    """
    上传文档到知识库

    Args:
        file: 文件
        category: 分类
        industry: 行业
        title: 标题

    Returns:
        上传结果
    """
    try:
        # 保存文件
        import os
        upload_dir = "./uploads"
        os.makedirs(upload_dir, exist_ok=True)

        file_path = os.path.join(upload_dir, file.filename)
        with open(file_path, "wb") as f:
            f.write(await file.read())

        # 处理文档
        chunks, metadata = document_manager.process_document(
            file_path=file_path,
            category=category,
            industry=industry
        )

        # 添加到向量库
        success = vector_store.add_documents(chunks, metadata)

        if success:
            return {
                "success": True,
                "message": "文档上传成功",
                "chunk_count": len(chunks)
            }
        else:
            raise HTTPException(status_code=500, detail="文档处理失败")

    except Exception as e:
        logger.error(f"文档上传失败: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/api/knowledge/stats", response_model=KnowledgeStatsResponse)
async def get_knowledge_stats():
    """
    获取知识库统计信息

    Returns:
        统计信息
    """
    try:
        stats = vector_store.get_stats()
        return KnowledgeStatsResponse(
            total_documents=stats['total_documents'],
            total_chunks=stats['total_documents'],  # ChromaDB存储的是分块
            embedding_model=stats['embedding_model']
        )
    except Exception as e:
        logger.error(f"获取统计信息失败: {e}")
        raise HTTPException(status_code=500, detail="获取统计信息失败")


@router.post("/api/order/query", response_model=OrderResponse)
async def query_order(request: OrderQueryRequest):
    """
    查询订单

    Args:
        request: 订单查询请求

    Returns:
        订单信息
    """
    try:
        if request.order_no:
            order = order_service.get_order_by_no(request.order_no)
        else:
            raise HTTPException(status_code=400, detail="请提供订单号")

        if order:
            return OrderResponse(**order)
        else:
            raise HTTPException(status_code=404, detail="未找到订单")

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"查询订单失败: {e}")
        raise HTTPException(status_code=500, detail="查询订单失败")


@router.post("/api/product/search", response_model=list[ProductResponse])
async def search_products(request: ProductSearchRequest):
    """
    搜索产品

    Args:
        request: 产品搜索请求

    Returns:
        产品列表
    """
    try:
        if request.keyword:
            products = product_service.search_products(request.keyword, request.limit)
        elif request.category:
            products = product_service.get_products_by_category(request.category, request.limit)
        else:
            products = product_service.get_hot_products(request.limit)

        return [ProductResponse(**product) for product in products]

    except Exception as e:
        logger.error(f"搜索产品失败: {e}")
        raise HTTPException(status_code=500, detail="搜索产品失败")


@router.post("/api/ticket/create", response_model=TicketResponse)
async def create_ticket(request: TicketCreateRequest):
    """
    创建售后工单

    Args:
        request: 工单创建请求

    Returns:
        工单信息
    """
    try:
        ticket_no = after_sales_service.create_ticket(
            user_id=request.user_id,
            ticket_type=request.ticket_type,
            title=request.title,
            description=request.description,
            priority=request.priority,
            order_id=request.order_id
        )

        if ticket_no:
            # 查询工单详情
            ticket_info = after_sales_service.get_ticket_info(ticket_no)
            if ticket_info:
                return TicketResponse(**ticket_info)

        raise HTTPException(status_code=500, detail="创建工单失败")

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"创建工单失败: {e}")
        raise HTTPException(status_code=500, detail="创建工单失败")