"""
调试检索引擎完整流程
"""
import asyncio
from agent.task_orchestrator import TaskOrchestrator
from loguru import logger

async def debug_flow():
    query = "退货政策是什么？"
    user_id = "2"
    session_id = "test_session"

    logger.info("=" * 60)
    logger.info("调试检索引擎完整流程")
    logger.info("=" * 60)
    logger.info(f"查询: {query}")
    logger.info(f"用户ID: {user_id}")
    logger.info(f"会话ID: {session_id}")

    # 创建编排器
    orchestrator = TaskOrchestrator()

    # 执行处理
    logger.info("\n开始处理...")
    response_stream = orchestrator.process(query, user_id, session_id)

    # 收集所有响应
    full_response = ""
    received_intent = False
    received_sources = False

    async for chunk in response_stream:
        chunk_type = chunk.get('type')
        
        if chunk_type == 'intent':
            logger.info(f"\n收到意图识别:")
            logger.info(f"  意图: {chunk.get('intent')}")
            logger.info(f"  置信度: {chunk.get('confidence')}")
            logger.info(f"  实体: {chunk.get('entities')}")
            received_intent = True
            
        elif chunk_type == 'sources':
            logger.info(f"\n收到检索来源:")
            logger.info(f"  来源: {chunk.get('sources')}")
            received_sources = True
            
        elif chunk_type == 'response':
            content = chunk.get('content', '')
            full_response += content
            
        elif chunk_type == 'error':
            logger.error(f"\n收到错误: {chunk.get('message')}")

    logger.info("\n" + "=" * 60)
    logger.info("调试总结")
    logger.info("=" * 60)
    logger.info(f"收到意图: {received_intent}")
    logger.info(f"收到来源: {received_sources}")
    logger.info(f"响应长度: {len(full_response)} 字符")
    
    if full_response:
        logger.info("\n最终响应:")
        logger.info(full_response)
    else:
        logger.warning("\n最终响应为空！")

if __name__ == "__main__":
    asyncio.run(debug_flow())