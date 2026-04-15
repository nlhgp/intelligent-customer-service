"""
检索引擎
负责RAG检索和结果重排序
"""
from typing import List, Dict, Optional
from loguru import logger
from config import settings
from rag.vector_store import vector_store
from database.mysql_client import mysql_client


class RetrievalEngine:
    """RAG检索引擎"""

    def __init__(self):
        """初始化检索引擎"""
        self.top_k = settings.top_k
        self.similarity_threshold = settings.similarity_threshold
        self.max_context_length = settings.max_context_length

    def retrieve(self, query: str, filters: Optional[Dict] = None) -> List[Dict]:
        """
        检索相关文档

        Args:
            query: 查询文本
            filters: 过滤条件（如行业、分类）

        Returns:
            检索结果列表
        """
        try:
            # 向量检索
            vector_results = vector_store.search(query, self.top_k, filters)

            # 临时禁用相似度过滤，直接使用所有检索结果
            filtered_results = vector_results

            # 如果向量检索结果不足，补充关键词检索
            if len(filtered_results) < self.top_k:
                keyword_results = self._keyword_search(query, filters)
                # 合并结果并去重
                filtered_results = self._merge_results(filtered_results, keyword_results)

            # 重排序
            ranked_results = self._rerank(query, filtered_results)

            # 限制返回数量
            return ranked_results[:self.top_k]

        except Exception as e:
            logger.error(f"检索失败: {e}")
            return []

    def _keyword_search(self, query: str, filters: Optional[Dict] = None) -> List[Dict]:
        """
        关键词检索（MySQL）

        Args:
            query: 查询文本
            filters: 过滤条件

        Returns:
            检索结果
        """
        try:
            category = filters.get('category') if filters else None

            # 提取关键词
            keywords = self._extract_keywords(query)

            # 查询MySQL
            results = mysql_client.get_knowledge(
                keywords=keywords,
                category=category,
                limit=self.top_k
            )

            # 格式化结果
            formatted_results = []
            for result in results:
                formatted_results.append({
                    'content': result['content'],
                    'metadata': {
                        'title': result['title'],
                        'category': result['category'],
                        'industry': result['industry']
                    },
                    'similarity': 0.6,  # 关键词匹配默认相似度
                    'source': 'mysql'
                })

            return formatted_results

        except Exception as e:
            logger.error(f"关键词检索失败: {e}")
            return []

    def _extract_keywords(self, text: str) -> str:
        """提取关键词"""
        try:
            import jieba
            words = jieba.cut(text)
            keywords = [word for word in words if len(word) >= 2]
            return " ".join(keywords[:5])  # 取前5个关键词
        except ImportError:
            return text

    def _merge_results(self, vector_results: List[Dict], keyword_results: List[Dict]) -> List[Dict]:
        """合并检索结果"""
        # 简单合并，实际可以根据内容去重
        merged = vector_results.copy()

        # 添加关键词检索结果
        for kr in keyword_results:
            # 检查是否已存在相似内容
            exists = False
            for vr in vector_results:
                if self._is_similar_content(vr['content'], kr['content']):
                    exists = True
                    break

            if not exists:
                merged.append(kr)

        return merged

    def _is_similar_content(self, content1: str, content2: str) -> bool:
        """判断内容是否相似"""
        # 简单实现：检查重叠度
        overlap = len(set(content1) & set(content2)) / min(len(content1), len(content2))
        return overlap > 0.5

    def _rerank(self, query: str, results: List[Dict]) -> List[Dict]:
        """
        重排序检索结果

        Args:
            query: 查询文本
            results: 检索结果

        Returns:
            重排序后的结果
        """
        if not results:
            return results

        # 多维度评分
        for result in results:
            score = 0

            # 1. 相似度评分（权重0.4）
            score += result['similarity'] * 0.4

            # 2. 标题匹配度（权重0.3）
            if 'metadata' in result and 'title' in result['metadata']:
                title_match = self._calculate_match(query, result['metadata']['title'])
                score += title_match * 0.3

            # 3. 内容长度评分（权重0.2）
            content_length = len(result['content'])
            length_score = min(content_length / 1000, 1.0)  # 标准化到0-1
            score += length_score * 0.2

            # 4. 来源评分（权重0.1）
            if result.get('source') == 'mysql':
                score += 0.1  # 优先返回MySQL中确认的知识

            result['score'] = score

        # 按分数排序
        ranked = sorted(results, key=lambda x: x['score'], reverse=True)

        return ranked

    def _calculate_match(self, query: str, text: str) -> float:
        """计算匹配度"""
        query_words = set(query.lower().split())
        text_words = set(text.lower().split())

        if not query_words:
            return 0.0

        overlap = len(query_words & text_words)
        return overlap / len(query_words)

    def format_context(self, results: List[Dict]) -> str:
        """
        格式化上下文

        Args:
            results: 检索结果

        Returns:
            格式化的上下文文本
        """
        if not results:
            return "未找到相关信息。"

        context_parts = []

        for i, result in enumerate(results):
            metadata = result.get('metadata', {})
            title = metadata.get('title', f'参考文档{i+1}')
            content = result['content']

            # 截断过长的内容
            if len(content) > 500:
                content = content[:500] + "..."

            context_parts.append(f"【{title}】\n{content}")

        return "\n\n".join(context_parts)

    def hybrid_search(self, query: str, keyword: Optional[str] = None,
                     filters: Optional[Dict] = None) -> List[Dict]:
        """
        混合检索（向量 + 关键词）

        Args:
            query: 查询文本
            keyword: 关键词
            filters: 过滤条件

        Returns:
            检索结果
        """
        # 向量检索
        vector_results = self.retrieve(query, filters)

        # 如果提供了关键词，进行关键词检索
        if keyword:
            keyword_results = self._keyword_search(keyword, filters)
            # 合并并重排序
            vector_results = self._merge_results(vector_results, keyword_results)
            vector_results = self._rerank(query, vector_results)

        return vector_results[:self.top_k]


# 全局检索引擎实例
retrieval_engine = RetrievalEngine()
