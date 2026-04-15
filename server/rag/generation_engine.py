"""
生成引擎
负责Prompt构建和LLM调用
"""
from typing import List, Dict, Optional, AsyncGenerator
from loguru import logger
from config import settings

try:
    from openai import OpenAI, AsyncOpenAI
except ImportError:
    logger.warning("OpenAI库未安装，请安装：pip install openai")


class GenerationEngine:
    """LLM生成引擎"""

    def __init__(self):
        """初始化生成引擎"""
        self.client = None
        self.async_client = None
        self.model = settings.openai_model
        self.max_tokens = settings.max_tokens
        self.temperature = settings.temperature
        self.stream = settings.stream
        self._init_clients()

    def _init_clients(self):
        """初始化OpenAI客户端"""
        try:
            self.client = OpenAI(
                api_key=settings.openai_api_key,
                base_url=settings.openai_base_url
            )
            self.async_client = AsyncOpenAI(
                api_key=settings.openai_api_key,
                base_url=settings.openai_base_url
            )
            logger.info("OpenAI客户端初始化成功")
        except Exception as e:
            logger.error(f"OpenAI客户端初始化失败: {e}")

    def build_prompt(self, query: str, context: str, chat_history: Optional[List[Dict]] = None,
                    system_instruction: Optional[str] = None) -> str:
        """
        构建Prompt

        Args:
            query: 用户问题
            context: 检索到的上下文
            chat_history: 聊天历史
            system_instruction: 系统指令

        Returns:
            完整的Prompt
        """
        # 系统提示
        if not system_instruction:
            system_instruction = """你是宿州市企业客服大模型助手，专门为预制菜、物流、家电、机械制造等行业提供智能客服服务。

你的职责：
1. 根据提供的知识库内容回答用户问题
2. 如果知识库中没有相关信息，诚实地告知用户
3. 保持专业、友好的语气
4. 回答要准确、具体，避免模糊
5. 需要查询订单/售后时，引导用户提供必要信息

注意事项：
- 只基于提供的上下文回答，不要编造信息
- 如果不确定，建议用户联系人工客服
- 保持回答简洁明了，避免冗长"""

        # 构建对话历史
        history_text = ""
        if chat_history:
            history_text = "\n\n历史对话：\n"
            for msg in chat_history[-5:]:  # 只保留最近5轮对话
                role = "用户" if msg.get('role') == 'user' else "助手"
                history_text += f"{role}: {msg.get('content', '')}\n"

        # 构建完整Prompt
        prompt = f"""{system_instruction}

相关知识：
{context}
{history_text}

用户问题：{query}

请基于以上信息回答用户问题。"""

        return prompt

    def generate(self, query: str, context: str, chat_history: Optional[List[Dict]] = None,
                system_instruction: Optional[str] = None) -> Optional[str]:
        """
        生成回答（非流式）

        Args:
            query: 用户问题
            context: 上下文
            chat_history: 聊天历史
            system_instruction: 系统指令

        Returns:
            生成的回答
        """
        try:
            # 构建Prompt
            prompt = self.build_prompt(query, context, chat_history, system_instruction)

            # 构建消息列表
            messages = [
                {"role": "system", "content": "你是一个专业的客服助手。"},
                {"role": "user", "content": prompt}
            ]

            # 调用LLM
            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                max_tokens=self.max_tokens,
                temperature=self.temperature,
                stream=False
            )

            answer = response.choices[0].message.content
            return answer

        except Exception as e:
            logger.error(f"生成回答失败: {e}")
            return None

    async def generate_stream(self, query: str, context: str,
                             chat_history: Optional[List[Dict]] = None,
                             system_instruction: Optional[str] = None) -> AsyncGenerator[str, None]:
        """
        生成回答（流式）

        Args:
            query: 用户问题
            context: 上下文
            chat_history: 聊天历史
            system_instruction: 系统指令

        Yields:
            生成的文本片段
        """
        try:
            # 构建Prompt
            prompt = self.build_prompt(query, context, chat_history, system_instruction)

            # 构建消息列表
            messages = [
                {"role": "system", "content": "你是一个专业的客服助手。"},
                {"role": "user", "content": prompt}
            ]

            # 调用LLM（流式）
            stream = await self.async_client.chat.completions.create(
                model=self.model,
                messages=messages,
                max_tokens=self.max_tokens,
                temperature=self.temperature,
                stream=True
            )

            # 逐块返回
            async for chunk in stream:
                if chunk.choices and chunk.choices[0].delta.content:
                    yield chunk.choices[0].delta.content

        except Exception as e:
            logger.error(f"流式生成失败: {e}")
            yield "抱歉，生成回答时出现错误，请稍后再试。"

    def generate_with_rag(self, query: str, retrieval_results: List[Dict],
                         chat_history: Optional[List[Dict]] = None) -> Optional[str]:
        """
        使用RAG生成回答

        Args:
            query: 用户问题
            retrieval_results: 检索结果
            chat_history: 聊天历史

        Returns:
            生成的回答
        """
        # 格式化上下文
        context = "\n\n".join([r['content'] for r in retrieval_results])

        # 生成回答
        return self.generate(query, context, chat_history)

    def get_intent_from_query(self, query: str) -> str:
        """
        从问题中识别意图

        Args:
            query: 用户问题

        Returns:
            意图类型
        """
        intent_keywords = {
            'order_query': ['订单', '查单', '查询订单', '订单状态', '物流', '配送'],
            'product_query': ['产品', '商品', '价格', '规格', '参数'],
            'product_recommend': ['推荐', '建议', '有什么', '什么好'],
            'after_sales': ['售后', '退换', '投诉', '保修', '维修', '退款'],
            'consultation': ['咨询', '问题', '如何', '怎么']
        }

        query_lower = query.lower()

        for intent, keywords in intent_keywords.items():
            if any(keyword in query_lower for keyword in keywords):
                return intent

        return 'general'


# 全局生成引擎实例
generation_engine = GenerationEngine()
