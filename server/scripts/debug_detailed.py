"""
详细调试检索过程
"""
from database.chroma_client import chroma_client
from rag.vector_store import vector_store
from loguru import logger

if __name__ == "__main__":
    logger.info("=" * 60)
    logger.info("详细调试检索过程")
    logger.info("=" * 60)

    query = "退货政策是什么？"

    # 1. 检查集合信息
    logger.info(f"\n1. 集合信息:")
    logger.info(f"   集合名称: {chroma_client.collection.name}")
    logger.info(f"   文档数量: {chroma_client.get_collection_count()}")
    logger.info(f"   有embedding函数: {chroma_client.embedding_function is not None}")

    # 2. 测试embedding函数
    logger.info(f"\n2. 测试embedding函数:")
    if chroma_client.embedding_function:
        test_embedding = chroma_client.embedding_function([query])
        logger.info(f"   向量维度: {len(test_embedding[0])}")
        logger.info(f"   向量类型: {type(test_embedding[0])}")
        logger.info(f"   前5个值: {test_embedding[0][:5]}")

    # 3. 测试查询（使用query_embeddings）
    logger.info(f"\n3. 测试查询（使用query_embeddings）:")
    if chroma_client.embedding_function:
        query_embeddings = chroma_client.embedding_function([query])
        # 转换为列表
        query_embeddings = [list(emb.tolist()) for emb in query_embeddings]
        
        results = chroma_client.collection.query(
            query_embeddings=query_embeddings,
            n_results=5
        )
        logger.info(f"   结果数量: {len(results['documents'][0]) if results['documents'] else 0}")
        if results['documents'] and results['documents'][0]:
            for i, doc in enumerate(results['documents'][0]):
                logger.info(f"   结果 {i+1}: {doc[:50]}...")

    # 4. 测试查询（使用query_texts）
    logger.info(f"\n4. 测试查询（使用query_texts）:")
    results2 = chroma_client.collection.query(
        query_texts=[query],
        n_results=5
    )
    logger.info(f"   结果数量: {len(results2['documents'][0]) if results2['documents'] else 0}")
    if results2['documents'] and results2['documents'][0]:
        for i, doc in enumerate(results2['documents'][0]):
            logger.info(f"   结果 {i+1}: {doc[:50]}...")

    # 5. 查看集合中的一些文档
    logger.info(f"\n5. 查看集合中的文档:")
    all_docs = chroma_client.collection.get(limit=2)
    if all_docs['documents']:
        for i, doc in enumerate(all_docs['documents']):
            logger.info(f"   文档 {i+1}: {doc[:50]}...")