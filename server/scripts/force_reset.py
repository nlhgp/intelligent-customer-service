"""
强制删除并重建ChromaDB集合
"""
from database.chroma_client import chroma_client
from loguru import logger

if __name__ == "__main__":
    logger.info("开始强制重置ChromaDB集合...")

    try:
        # 删除集合
        chroma_client.client.delete_collection("knowledge_base")
        logger.info("已删除集合 knowledge_base")
    except Exception as e:
        logger.error(f"删除集合失败: {e}")

    # 重新创建集合（使用新的embedding函数）
    chroma_client.get_or_create_collection("knowledge_base")
    logger.info("已创建新集合 knowledge_base")

    # 验证
    count = chroma_client.get_collection_count()
    logger.info(f"集合中当前文档数: {count}")

    if count == 0:
        logger.info("✓ 集合重置成功！请运行 python sync_knowledge.py 重新同步")
    else:
        logger.error("✗ 集合重置失败，文档数不为0")