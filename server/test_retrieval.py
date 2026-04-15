"""
直接测试检索引擎
"""
from rag.retrieval_engine import RetrievalEngine
from loguru import logger

if __name__ == "__main__":
    query = "退货政策是什么？"
    
    logger.info("=" * 60)
    logger.info("测试检索引擎")
    logger.info("=" * 60)
    logger.info(f"查询: {query}")
    
    # 创建检索引擎
    retrieval_engine = RetrievalEngine()
    
    # 执行检索
    logger.info(f"\n开始检索...")
    results = retrieval_engine.retrieve(query)
    
    logger.info(f"\n检索结果:")
    logger.info(f"  结果数量: {len(results)}")
    
    if results:
        for i, result in enumerate(results):
            logger.info(f"\n结果 {i+1}:")
            logger.info(f"  内容: {result.get('content', '')[:50]}...")
            logger.info(f"  相似度: {result.get('similarity', 0):.4f}")
            logger.info(f"  距离: {result.get('distance', 0):.4f}")
            logger.info(f"  元数据: {result.get('metadata', {})}")
    else:
        logger.warning("  没有检索到任何结果！")