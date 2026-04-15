"""
检查相似度值
"""
from database.chroma_client import chroma_client
from config import settings
from loguru import logger

if __name__ == "__main__":
    query = "退货政策是什么？"

    logger.info(f"查询: {query}")
    logger.info(f"相似度阈值: {settings.similarity_threshold}")

    # 确保集合已初始化
    if not chroma_client.collection:
        chroma_client.get_or_create_collection("knowledge_base")

    # 执行检索
    results = chroma_client.collection.query(
        query_texts=[query],
        n_results=5
    )

    logger.info(f"\n原始检索结果:")
    if results['documents'] and results['documents'][0]:
        for i, doc in enumerate(results['documents'][0]):
            distance = results['distances'][0][i] if results['distances'] else 0.0
            similarity = 1.0 - distance
            logger.info(f"\n结果 {i+1}:")
            logger.info(f"  内容: {doc[:50]}...")
            logger.info(f"  距离: {distance:.4f}")
            logger.info(f"  相似度: {similarity:.4f}")
            logger.info(f"  是否通过阈值: {similarity >= settings.similarity_threshold}")