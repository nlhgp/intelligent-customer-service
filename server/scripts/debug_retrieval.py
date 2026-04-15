"""
调试RAG检索
"""
from rag.retrieval_engine import retrieval_engine
from rag.vector_store import vector_store
from loguru import logger

if __name__ == "__main__":
    # 测试查询
    query = "退货政策是什么？"

    logger.info(f"测试查询: {query}")
    logger.info(f"向量库统计: {vector_store.get_stats()}")

    # 执行检索
    results = retrieval_engine.retrieve(query)

    logger.info(f"检索结果数量: {len(results)}")

    for i, result in enumerate(results):
        logger.info(f"\n结果 {i+1}:")
        logger.info(f"  相似度: {result['similarity']}")
        logger.info(f"  内容: {result['content'][:100]}...")
        logger.info(f"  元数据: {result.get('metadata', {})}")

    # 测试上下文格式化
    if results:
        context = retrieval_engine.format_context(results)
        logger.info(f"\n格式化的上下文:\n{context}")