"""
任务编排器
根据意图选择合适的处理工具和流程
"""
from typing import Dict, List, Optional, AsyncGenerator
from loguru import logger
from agent.intent_classifier import intent_classifier
from rag.retrieval_engine import retrieval_engine
from rag.generation_engine import generation_engine
from database.mysql_client import mysql_client


class TaskOrchestrator:
    """任务编排器"""

    def __init__(self):
        """初始化任务编排器"""
        self.intent_classifier = intent_classifier
        self.retrieval_engine = retrieval_engine
        self.generation_engine = generation_engine

    async def process(self, query: str, user_id: str, session_id: str,
                     chat_history: Optional[List[Dict]] = None) -> AsyncGenerator[Dict, None]:
        """
        处理用户请求

        Args:
            query: 用户问题
            user_id: 用户ID
            session_id: 会话ID
            chat_history: 聊天历史

        Yields:
            处理结果
        """
        try:
            # 1. 意图识别
            intent_result = self.intent_classifier.classify(query)
            intent = intent_result['intent']
            confidence = intent_result['confidence']
            entities = intent_result.get('entities', {})

            logger.info(f"意图识别: {intent}, 置信度: {confidence}, 实体: {entities}")

            # 发送意图识别结果
            yield {
                'type': 'intent',
                'intent': intent,
                'confidence': confidence,
                'entities': entities
            }

            # 2. 根据意图选择处理流程
            if intent == 'order_query':
                async for result in self._handle_order_query(query, entities, chat_history):
                    yield result

            elif intent == 'product_query':
                async for result in self._handle_product_query(query, entities, chat_history):
                    yield result

            elif intent == 'product_recommend':
                async for result in self._handle_product_recommend(query, entities, chat_history):
                    yield result

            elif intent == 'after_sales':
                async for result in self._handle_after_sales(query, entities, chat_history):
                    yield result

            elif intent == 'payment':
                async for result in self._handle_payment(query, chat_history):
                    yield result

            elif intent == 'greeting':
                async for result in self._handle_greeting():
                    yield result

            elif intent == 'farewell':
                async for result in self._handle_farewell():
                    yield result

            else:  # consultation 或 general
                async for result in self._handle_consultation(query, entities, chat_history):
                    yield result

            # 3. 保存聊天记录
            self._save_chat_message(session_id, user_id, 'user', query, intent, confidence)

        except Exception as e:
            logger.error(f"处理请求失败: {e}")
            yield {
                'type': 'error',
                'message': '抱歉，处理您的请求时出现错误，请稍后再试。'
            }

    async def _handle_order_query(self, query: str, entities: Dict,
                                   chat_history: Optional[List[Dict]] = None) -> AsyncGenerator[Dict, None]:
        """处理订单查询"""
        order_no = entities.get('order_no')
        phone = entities.get('phone')

        if order_no:
            # 根据订单号查询
            order = mysql_client.get_order(order_no)
            if order:
                context = f"订单信息：\n订单号：{order['order_no']}\n状态：{order['order_status']}\n金额：{order['total_amount']}\n下单时间：{order['order_time']}"
                if order['tracking_number']:
                    context += f"\n物流单号：{order['tracking_number']}"
            else:
                context = f"未找到订单号为 {order_no} 的订单。"
        elif phone:
            # 根据手机号查询
            context = f"请提供订单号以便查询，或提供更详细的信息。"
        else:
            # 引导用户提供信息
            context = "请提供您的订单号或手机号，我将为您查询订单信息。"

        # 生成回答
        async for chunk in self.generation_engine.generate_stream(query, context, chat_history):
            yield {
                'type': 'response',
                'content': chunk
            }

    async def _handle_product_query(self, query: str, entities: Dict,
                                     chat_history: Optional[List[Dict]] = None) -> AsyncGenerator[Dict, None]:
        """处理产品咨询"""
        product_name = entities.get('product_name', query)

        # 搜索产品
        products = mysql_client.search_products(product_name, limit=3)

        if products:
            context = "相关产品信息：\n"
            for product in products:
                context += f"\n【{product['name']}】\n"
                context += f"价格：￥{product['price']}\n"
                context += f"描述：{product['description']}\n"
        else:
            context = "未找到相关产品信息。"

        # 生成回答
        async for chunk in self.generation_engine.generate_stream(query, context, chat_history):
            yield {
                'type': 'response',
                'content': chunk
            }

    async def _handle_product_recommend(self, query: str, entities: Dict,
                                        chat_history: Optional[List[Dict]] = None) -> AsyncGenerator[Dict, None]:
        """处理产品推荐"""
        # 获取热门产品
        products = mysql_client.get_products(limit=5)

        if products:
            context = "为您推荐以下热门产品：\n"
            for product in products:
                context += f"\n【{product['name']}】\n"
                context += f"价格：￥{product['price']}\n"
                context += f"描述：{product['description']}\n"
        else:
            context = "暂无推荐产品。"

        # 生成回答
        async for chunk in self.generation_engine.generate_stream(query, context, chat_history):
            yield {
                'type': 'response',
                'content': chunk
            }

    async def _handle_after_sales(self, query: str, entities: Dict,
                                   chat_history: Optional[List[Dict]] = None) -> AsyncGenerator[Dict, None]:
        """处理售后服务"""
        context = """售后服务信息：
1. 退货政策：支持7天无理由退货
2. 保修说明：产品提供一年质保
3. 投诉流程：提供订单号或产品编号，我们会在24小时内响应
4. 联系方式：可在此提交售后工单"""

        # 生成回答
        async for chunk in self.generation_engine.generate_stream(query, context, chat_history):
            yield {
                'type': 'response',
                'content': chunk
            }

    async def _handle_payment(self, query: str,
                             chat_history: Optional[List[Dict]] = None) -> AsyncGenerator[Dict, None]:
        """处理支付问题"""
        context = """支付方式说明：
1. 支持的支付方式：微信支付、支付宝、银行卡支付
2. 在线支付支持24小时到账
3. 如遇支付问题，请联系客服"""

        # 生成回答
        async for chunk in self.generation_engine.generate_stream(query, context, chat_history):
            yield {
                'type': 'response',
                'content': chunk
            }

    async def _handle_greeting(self) -> AsyncGenerator[Dict, None]:
        """处理问候"""
        yield {
            'type': 'response',
            'content': '您好！我是智能客服助手，很高兴为您服务。请问有什么可以帮您？'
        }

    async def _handle_farewell(self) -> AsyncGenerator[Dict, None]:
        """处理告别"""
        yield {
            'type': 'response',
            'content': '感谢您的咨询，祝您生活愉快！如有需要，随时联系我。'
        }

    async def _handle_consultation(self, query: str, entities: Dict,
                                   chat_history: Optional[List[Dict]] = None) -> AsyncGenerator[Dict, None]:
        """处理一般咨询（使用RAG）"""
        # RAG检索
        retrieval_results = self.retrieval_engine.retrieve(query)

        if retrieval_results:
            # 格式化上下文
            context = self.retrieval_engine.format_context(retrieval_results)

            # 发送检索到的来源
            yield {
                'type': 'sources',
                'sources': [r.get('metadata', {}).get('title', '') for r in retrieval_results[:3]]
            }
        else:
            context = "知识库中没有找到相关信息，我将尽力回答您的问题。"

        # 生成回答
        async for chunk in self.generation_engine.generate_stream(query, context, chat_history):
            yield {
                'type': 'response',
                'content': chunk
            }

    def _save_chat_message(self, session_id: str, user_id: str, message_type: str,
                          message_content: str, intent_type: str, confidence: float):
        """保存聊天记录"""
        try:
            mysql_client.save_chat_message(
                session_id=session_id,
                user_id=int(user_id),
                message_type=message_type,
                message_content=message_content,
                intent_type=intent_type,
                confidence=confidence
            )
        except Exception as e:
            logger.error(f"保存聊天记录失败: {e}")


# 全局任务编排器实例
task_orchestrator = TaskOrchestrator()
