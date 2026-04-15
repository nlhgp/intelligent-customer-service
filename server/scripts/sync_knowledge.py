"""
同步MySQL知识库到ChromaDB向量库
"""
from database.mysql_client import mysql_client
from rag.vector_store import vector_store
from rag.document_manager import document_manager
from loguru import logger


def sync_knowledge():
    """同步知识库到向量库"""
    logger.info("开始同步知识库...")

    # 从MySQL获取所有知识
    sql = "SELECT * FROM knowledge_base WHERE status = 'active'"
    results = mysql_client.execute_query(sql)

    logger.info(f"从MySQL获取到 {len(results)} 条知识")

    # 为每条知识创建向量
    for i, knowledge in enumerate(results):
        try:
            # 准备数据
            chunks = [knowledge['content']]
            metadata = {
                'file_name': knowledge['title'],
                'file_path': f"mysql_id_{knowledge['id']}",
                'category': knowledge['category'],
                'industry': knowledge['industry'],
                'title': knowledge['title'],
                'chunk_count': 1,
                'mysql_id': knowledge['id']
            }

            # 添加到向量库
            success = vector_store.add_documents(chunks, metadata)

            if success:
                logger.info(f"[{i+1}/{len(results)}] 成功同步: {knowledge['title']}")
            else:
                logger.error(f"[{i+1}/{len(results)}] 失败: {knowledge['title']}")

        except Exception as e:
            logger.error(f"[{i+1}/{len(results)}] 错误: {e}")

    logger.info("同步完成！")

    # 显示统计信息
    stats = vector_store.get_stats()
    logger.info(f"向量库统计: {stats}")


if __name__ == "__main__":
    sync_knowledge()