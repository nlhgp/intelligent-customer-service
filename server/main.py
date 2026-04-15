"""
FastAPI主程序
"""
import os
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from loguru import logger
from config import settings
from api.routes import router

# 创建必要的目录
os.makedirs("./logs", exist_ok=True)
os.makedirs("./data/chroma", exist_ok=True)
os.makedirs("./uploads", exist_ok=True)

# 配置日志
logger.add(
    settings.log_file,
    rotation="500 MB",
    retention="10 days",
    level=settings.log_level,
    format="{time:YYYY-MM-DD HH:mm:ss} | {level: <8} | {name}:{function}:{line} - {message}"
)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """应用生命周期管理"""
    # 启动时执行
    logger.info(f"🚀 {settings.app_name} v{settings.app_version} 启动中...")
    logger.info(f"📝 配置加载完成")
    logger.info(f"🔗 MySQL: {settings.mysql_host}:{settings.mysql_port}")
    logger.info(f"🔗 ChromaDB: {settings.chroma_persist_dir}")
    logger.info(f"🤖 LLM: {settings.openai_model}")

    yield

    # 关闭时执行
    logger.info("👋 应用正在关闭...")


# 创建FastAPI应用
app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    description="AI客服大模型后端服务",
    lifespan=lifespan
)

# 配置CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 生产环境需要限制
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 注册路由
app.include_router(router, prefix="", tags=["API"])

# 挂载静态文件
app.mount("/uploads", StaticFiles(directory="./uploads"), name="uploads")


@app.get("/")
async def root():
    """根路径"""
    return {
        "name": settings.app_name,
        "version": settings.app_version,
        "status": "running",
        "docs": "/docs",
        "health": "/health"
    }


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "main:app",
        host=settings.host,
        port=settings.port,
        reload=settings.debug,
        log_level=settings.log_level.lower()
    )