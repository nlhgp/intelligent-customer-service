"""
重置ChromaDB集合
"""
from database.chroma_client import chroma_client
from loguru import logger

if __name__ == "__main__":
    logger.info("开始重置ChromaDB集合...")
    success = chroma_client.reset_collection("knowledge_base")

    if success:
        logger.info("ChromaDB集合重置成功！")
        logger.info("请运行 python sync_knowledge.py 重新同步知识库")
    else:
        logger.error("ChromaDB集合重置失败")