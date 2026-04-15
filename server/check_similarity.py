"""
调试检索引擎流程
"""
from agent.task_orchestrator import TaskOrchestrator
from loguru import logger

if __name__ == "__main__":
    query = "退货政策是什么？"
    user_id = "2"
    session_id = "test_session"

    logger.info("=" * 60)
    logger.info("调试检索引擎流程")
    logger.info("=" * 60)
    logger.info(f"查询: {query}")
    logger.info(f"用户ID: {user_id}")
    logger.info(f"会话ID: {session_id}")

    # 创建编排器
    orchestrator = TaskOrchestrator()

    # 执行处理
    logger.info("\n开始处理...")
    result = orchestrator.process(query, user_id, session_id)

    logger.info("\n" + "=" * 60)
    logger.info("处理结果")
    logger.info("=" * 60)
    logger.info(f"意图: {result.get('intent')}")
    logger.info(f"置信度: {result.get('confidence')}")
    logger.info(f"响应: {result.get('response')}")
    logger.info(f"来源: {result.get('sources')}")