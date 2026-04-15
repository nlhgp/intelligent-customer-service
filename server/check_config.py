"""
检查配置加载
"""
from config import settings
from rag.retrieval_engine import RetrievalEngine
from loguru import logger

if __name__ == "__main__":
    logger.info("=" * 60)
    logger.info("检查配置加载")
    logger.info("=" * 60)
    
    logger.info(f"\n全局配置:")
    logger.info(f"  similarity_threshold: {settings.similarity_threshold}")
    
    # 创建检索引擎实例
    retrieval_engine = RetrievalEngine()
    
    logger.info(f"\n检索引擎实例配置:")
    logger.info(f"  self.similarity_threshold: {retrieval_engine.similarity_threshold}")
    logger.info(f"  self.top_k: {retrieval_engine.top_k}")
    logger.info(f"  self.max_context_length: {retrieval_engine.max_context_length}")
    
    # 测试检索
    query = "退货政策是什么？"
    logger.info(f"\n测试检索: {query}")
    
    vector_results = retrieval_engine.retrieval_engine.vector_store.search(query, top_k=5)
    logger.info(f"向量检索结果数量: {len(vector_results)}")
    
    if vector_results:
        logger.info(f"前3个结果的相似度:")
        for i, result in enumerate(vector_results[:3]):
            similarity = result.get('similarity', 0)
            logger.info(f"  结果{i+1}: {similarity:.4f} (是否通过: {similarity >= retrieval_engine.similarity_threshold})")
    
    # 完整检索
    final_results = retrieval_engine.retrieve(query)
    logger.info(f"\n最终检索结果数量: {len(final_results)}")