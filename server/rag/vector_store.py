"""
向量存储器
负责文本向量化和向量数据库操作
"""
import hashlib
from typing import List, Dict, Optional, Any
from loguru import logger
from config import settings
from database.chroma_client import chroma_client
from database.mysql_client import mysql_client

try:
    import chromadb.utils.embedding_functions as embedding_functions
except ImportError:
    logger.warning("ChromaDB embedding functions 导入失败")


class VectorStore:
    """向量存储器"""

    def __init__(self):
        """初始化向量存储器"""
        self.embedding_function = None
        self.collection = None
        self.embedding_model = settings.openai_embedding_model
        self._init_embedding()
        self._init_collection()

    def _init_embedding(self):
        """初始化embedding函数"""
        try:
            # 使用ChromaDB内置的DefaultEmbeddingFunction（基于all-MiniLM-L6-v2）
            self.embedding_function = embedding_functions.DefaultEmbeddingFunction()
            self.embedding_model = 'all-MiniLM-L6-v2'
            logger.info("使用ChromaDB内置embedding模型: all-MiniLM-L6-v2")
        except Exception as e:
            logger.error(f"embedding模型初始化失败: {e}")

    def _init_collection(self):
        """初始化ChromaDB集合"""
        self.collection = chroma_client.get_or_create_collection("knowledge_base")

    def generate_embeddings(self, texts: List[str]) -> Optional[List[List[float]]]:
        """
        生成文本向量

        Args:
            texts: 文本列表

        Returns:
            向量列表
        """
        try:
            if self.embedding_function:
                embeddings = self.embedding_function(texts)
                # 转换numpy类型为Python原生类型
                result = []
                for emb in embeddings:
                    if hasattr(emb, 'tolist'):
                        # 如果是numpy数组，转换为列表
                        result.append([float(x) for x in emb.tolist()])
                    else:
                        # 如果已经是列表，转换每个元素为float
                        result.append([float(x) for x in emb])
                return result
            else:
                logger.error("没有可用的embedding函数")
                return None
        except Exception as e:
            logger.error(f"生成向量失败: {e}")
            return None

    def generate_embedding(self, text: str) -> Optional[List[float]]:
        """
        生成单个文本向量

        Args:
            text: 文本

        Returns:
            向量
        """
        embeddings = self.generate_embeddings([text])
        return embeddings[0] if embeddings else None

    def add_documents(self, chunks: List[str], metadata: Dict) -> bool:
        """
        添加文档到向量库

        Args:
            chunks: 文档分块列表
            metadata: 元数据

        Returns:
            是否成功
        """
        try:
            # 生成向量
            embeddings = self.generate_embeddings(chunks)
            if not embeddings:
                return False

            # 生成唯一ID
            doc_id_prefix = hashlib.md5(metadata['file_name'].encode()).hexdigest()[:8]

            ids = [f"{doc_id_prefix}_{i}" for i in range(len(chunks))]

            # 为每个分块添加元数据
            metadatas = []
            for i, chunk in enumerate(chunks):
                chunk_metadata = metadata.copy()
                chunk_metadata['chunk_index'] = i
                chunk_metadata['chunk_text'] = chunk[:200]  # 保存前200字符用于预览
                metadatas.append(chunk_metadata)

            # 添加到ChromaDB
            success = chroma_client.add_documents(
                documents=chunks,
                metadatas=metadatas,
                ids=ids,
                embeddings=embeddings
            )

            if success:
                # 保存到MySQL knowledge_base表
                self._save_to_mysql(chunks, metadata)

            return success

        except Exception as e:
            logger.error(f"添加文档失败: {e}")
            return False

    def _save_to_mysql(self, chunks: List[str], metadata: Dict):
        """保存文档信息到MySQL"""
        try:
            # 将所有分块合并为完整内容
            full_content = "\n\n".join(chunks)

            # 生成关键词
            keywords = self._extract_keywords(full_content)

            # 插入数据库
            mysql_client.add_knowledge(
                category=metadata['category'],
                title=metadata['title'],
                content=full_content,
                keywords=keywords,
                industry=metadata['industry'],
                priority=0,
                created_by=1
            )

            logger.info(f"文档信息已保存到MySQL: {metadata['title']}")

        except Exception as e:
            logger.error(f"保存到MySQL失败: {e}")

    def _extract_keywords(self, text: str) -> str:
        """提取关键词"""
        # 简单实现：使用高频词
        try:
            import jieba
            words = jieba.cut(text)
            word_freq = {}

            for word in words:
                if len(word) >= 2:  # 至少2个字符
                    word_freq[word] = word_freq.get(word, 0) + 1

            # 取前10个高频词
            sorted_words = sorted(word_freq.items(), key=lambda x: x[1], reverse=True)
            keywords = [word for word, freq in sorted_words[:10]]
            return ",".join(keywords)

        except ImportError:
            # 如果没有jieba，使用简单策略
            return "知识,问答,客服"

    def search(self, query: str, top_k: int = 5, filters: Optional[Dict] = None) -> List[Dict]:
        """
        向量检索

        Args:
            query: 查询文本
            top_k: 返回数量
            filters: 过滤条件

        Returns:
            检索结果列表
        """
        try:
            # 查询ChromaDB
            results = chroma_client.query(
                query_texts=[query],
                n_results=top_k,
                where=filters
            )

            # 格式化结果
            formatted_results = []
            if results['documents'] and results['documents'][0]:
                for i, doc in enumerate(results['documents'][0]):
                    formatted_results.append({
                        'content': doc,
                        'metadata': results['metadatas'][0][i] if results['metadatas'] else {},
                        'distance': results['distances'][0][i] if results['distances'] else 0.0,
                        'similarity': 1.0 - results['distances'][0][i] if results['distances'] else 1.0
                    })

            return formatted_results

        except Exception as e:
            logger.error(f"向量检索失败: {e}")
            return []

    def delete_by_file(self, file_name: str) -> bool:
        """
        根据文件名删除文档

        Args:
            file_name: 文件名

        Returns:
            是否成功
        """
        try:
            # 获取集合中所有文档
            results = chroma_client.collection.get()

            # 找到匹配的文档ID
            ids_to_delete = []
            for i, metadata in enumerate(results.get('metadatas', [])):
                if metadata.get('file_name') == file_name:
                    ids_to_delete.append(results['ids'][i])

            if ids_to_delete:
                chroma_client.delete(ids_to_delete)
                logger.info(f"已删除文档: {file_name}, 删除分块数: {len(ids_to_delete)}")
                return True

            return False

        except Exception as e:
            logger.error(f"删除文档失败: {e}")
            return False

    def get_stats(self) -> Dict:
        """获取统计信息"""
        try:
            count = chroma_client.get_collection_count()
            return {
                'total_documents': count,
                'embedding_model': self.embedding_model
            }
        except Exception as e:
            logger.error(f"获取统计信息失败: {e}")
            return {'total_documents': 0}


# 全局向量存储器实例
vector_store = VectorStore()