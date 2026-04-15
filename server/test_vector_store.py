"""
测试vector_store.search()
"""
from rag.vector_store import vector_store
from config import settings
from loguru import logger

if __name__ == "__main__":
    query = "退货政策是什么？"
    
    logger.info("=" * 60)
    logger.info("测试vector_store.search()")
    logger.info("=" * 60)
    logger.info(f"查询: {query}")
    logger.info(f"相似度阈值: {settings.similarity_threshold}")
    
    # 执行向量检索
    logger.info(f"\n开始向量检索...")
    vector_results = vector_store.search(query, top_k=5)
    
    logger.info(f"\n向量检索结果:")
    logger.info(f"  结果数量: {len(vector_results)}")
    
    if vector_results:
        for i, result in enumerate(vector_results):
            logger.info(f"\n结果 {i+1}:")
            logger.info(f"  内容: {result.get('content', '')[:50]}...")
            logger.info(f"  相似度: {result.get('similarity', 0):.4f}")
            logger.info(f"  距离: {result.get('distance', 0):.4f}")
            logger.info(f"  是否通过阈值: {result.get('similarity', 0) >= settings.similarity_threshold}")
    else:
        logger.warning("  没有检索到任何结果！")