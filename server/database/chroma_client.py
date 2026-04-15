"""
ChromaDB客户端
"""
import chromadb
from chromadb.config import Settings as ChromaSettings
from chromadb.utils import embedding_functions
from typing import List, Dict, Any, Optional
from loguru import logger
from config import settings


class ChromaClient:
    """ChromaDB向量数据库客户端"""

    def __init__(self):
        """初始化ChromaDB连接"""
        self.client = None
        self.collection = None
        self.embedding_function = None
        self.connect()
        self._init_embedding()

    def connect(self) -> bool:
        """连接ChromaDB"""
        try:
            # 使用持久化存储
            self.client = chromadb.PersistentClient(
                path=settings.chroma_persist_dir,
                settings=ChromaSettings(
                    anonymized_telemetry=False,
                    allow_reset=True
                )
            )
            logger.info("ChromaDB连接成功")
            return True
        except Exception as e:
            logger.error(f"ChromaDB连接失败: {e}")
            return False

    def _init_embedding(self):
        """初始化embedding函数"""
        try:
            # 使用与vector_store相同的embedding函数
            self.embedding_function = embedding_functions.DefaultEmbeddingFunction()
            logger.info("ChromaDB embedding函数初始化成功")
        except Exception as e:
            logger.error(f"ChromaDB embedding函数初始化失败: {e}")

    def get_or_create_collection(self, name: str = "knowledge_base") -> Any:
        """获取或创建集合"""
        try:
            # 检查集合是否存在
            try:
                # 尝试获取集合，看是否已指定embedding_function
                self.collection = self.client.get_collection(name)
                logger.info(f"使用现有集合 {name}")
            except:
                # 集合不存在，创建新集合
                if self.embedding_function:
                    self.collection = self.client.create_collection(
                        name=name,
                        metadata={"description": "知识库向量集合"},
                        embedding_function=self.embedding_function
                    )
                    logger.info(f"创建新集合 {name}，使用自定义embedding函数")
                else:
                    self.collection = self.client.create_collection(
                        name=name,
                        metadata={"description": "知识库向量集合"}
                    )
                    logger.info(f"创建新集合 {name}，使用默认embedding函数")

            return self.collection
        except Exception as e:
            logger.error(f"创建集合失败: {e}")
            return None

    def reset_collection(self, name: str = "knowledge_base") -> bool:
        """重置集合"""
        try:
            # 删除集合
            self.client.delete_collection(name)
            logger.info(f"已删除集合 {name}")

            # 重新创建
            self.get_or_create_collection(name)
            return True
        except Exception as e:
            logger.error(f"重置集合失败: {e}")
            return False

    def add_documents(self, documents: List[str], metadatas: List[Dict],
                     ids: List[str], embeddings: Optional[List] = None) -> bool:
        """添加文档到向量库"""
        try:
            if not self.collection:
                self.get_or_create_collection()

            self.collection.add(
                documents=documents,
                metadatas=metadatas,
                ids=ids,
                embeddings=embeddings
            )
            logger.info(f"成功添加 {len(documents)} 个文档")
            return True
        except Exception as e:
            logger.error(f"添加文档失败: {e}")
            return False

    def query(self, query_texts: List[str], n_results: int = 5,
             where: Optional[Dict] = None, where_document: Optional[Dict] = None) -> Dict:
        """查询向量库"""
        try:
            if not self.collection:
                self.get_or_create_collection()

            # 使用我们的embedding函数向量化查询文本
            if self.embedding_function and query_texts:
                query_embeddings = self.embedding_function(query_texts)
                # 转换numpy类型为Python原生类型
                if query_embeddings and hasattr(query_embeddings[0], 'tolist'):
                    query_embeddings = [list(emb.tolist()) for emb in query_embeddings]
                
                results = self.collection.query(
                    query_embeddings=query_embeddings,
                    n_results=n_results,
                    where=where,
                    where_document=where_document
                )
            else:
                # 使用默认方法
                results = self.collection.query(
                    query_texts=query_texts,
                    n_results=n_results,
                    where=where,
                    where_document=where_document
                )

            return results
        except Exception as e:
            logger.error(f"查询失败: {e}")
            return {"documents": [], "metadatas": [], "distances": []}

    def delete(self, ids: List[str]) -> bool:
        """删除文档"""
        try:
            if not self.collection:
                return False

            self.collection.delete(ids=ids)
            logger.info(f"成功删除 {len(ids)} 个文档")
            return True
        except Exception as e:
            logger.error(f"删除文档失败: {e}")
            return False

    def get_collection_count(self) -> int:
        """获取集合中文档数量"""
        try:
            if not self.collection:
                return 0
            return self.collection.count()
        except Exception as e:
            logger.error(f"获取文档数量失败: {e}")
            return 0

    def reset_collection(self, name: str = "knowledge_base") -> bool:
        """重置集合（删除所有数据）"""
        try:
            self.client.delete_collection(name)
            self.get_or_create_collection(name)
            logger.info(f"集合 {name} 已重置")
            return True
        except Exception as e:
            logger.error(f"重置集合失败: {e}")
            return False


# 全局ChromaDB客户端实例
chroma_client = ChromaClient()