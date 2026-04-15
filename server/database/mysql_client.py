"""
MySQL客户端
"""
import pymysql
from pymysql.cursors import DictCursor
from typing import List, Dict, Any, Optional
from loguru import logger
from config import settings


class MySQLClient:
    """MySQL数据库客户端"""

    def __init__(self):
        """初始化MySQL连接"""
        self.connection = None
        self.connect()

    def connect(self) -> bool:
        """连接MySQL数据库"""
        try:
            self.connection = pymysql.connect(
                host=settings.mysql_host,
                port=settings.mysql_port,
                user=settings.mysql_user,
                password=settings.mysql_password,
                database=settings.mysql_database,
                charset=settings.mysql_charset,
                cursorclass=DictCursor,
                autocommit=False
            )
            logger.info("MySQL连接成功")
            return True
        except Exception as e:
            logger.error(f"MySQL连接失败: {e}")
            return False

    def disconnect(self):
        """断开连接"""
        if self.connection:
            self.connection.close()
            logger.info("MySQL连接已关闭")

    def execute_query(self, sql: str, params: Optional[tuple] = None) -> List[Dict]:
        """执行查询语句"""
        try:
            with self.connection.cursor() as cursor:
                cursor.execute(sql, params or ())
                result = cursor.fetchall()
                self.connection.commit()
                return result
        except Exception as e:
            logger.error(f"查询执行失败: {e}")
            self.connection.rollback()
            return []

    def execute_update(self, sql: str, params: Optional[tuple] = None) -> int:
        """执行更新/插入/删除语句"""
        try:
            with self.connection.cursor() as cursor:
                affected_rows = cursor.execute(sql, params or ())
                self.connection.commit()
                return affected_rows
        except Exception as e:
            logger.error(f"更新执行失败: {e}")
            self.connection.rollback()
            return 0

    # 知识库相关方法
    def get_knowledge(self, keywords: str, category: Optional[str] = None, limit: int = 5) -> List[Dict]:
        """获取知识库内容"""
        try:
            if category:
                sql = """
                    SELECT * FROM knowledge_base
                    WHERE category = %s
                    AND (keywords LIKE %s OR title LIKE %s OR content LIKE %s)
                    AND status = 'active'
                    ORDER BY priority DESC, view_count DESC
                    LIMIT %s
                """
                params = (category, f"%{keywords}%", f"%{keywords}%", f"%{keywords}%", limit)
            else:
                sql = """
                    SELECT * FROM knowledge_base
                    WHERE keywords LIKE %s OR title LIKE %s OR content LIKE %s
                    AND status = 'active'
                    ORDER BY priority DESC, view_count DESC
                    LIMIT %s
                """
                params = (f"%{keywords}%", f"%{keywords}%", f"%{keywords}%", limit)

            return self.execute_query(sql, params)
        except Exception as e:
            logger.error(f"获取知识库失败: {e}")
            return []

    def add_knowledge(self, category: str, title: str, content: str, keywords: str,
                     industry: str, priority: int = 0, created_by: int = 1) -> int:
        """添加知识"""
        sql = """
            INSERT INTO knowledge_base (category, title, content, keywords, industry, priority, created_by)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        """
        return self.execute_update(sql, (category, title, content, keywords, industry, priority, created_by))

    # 订单相关方法
    def get_order(self, order_no: str) -> Optional[Dict]:
        """根据订单号查询订单"""
        sql = """
            SELECT o.*, u.username, u.nickname
            FROM orders o
            LEFT JOIN users u ON o.user_id = u.id
            WHERE o.order_no = %s
        """
        result = self.execute_query(sql, (order_no,))
        return result[0] if result else None

    def get_orders_by_user(self, user_id: int, limit: int = 10) -> List[Dict]:
        """根据用户ID查询订单"""
        sql = """
            SELECT * FROM orders
            WHERE user_id = %s
            ORDER BY order_time DESC
            LIMIT %s
        """
        return self.execute_query(sql, (user_id, limit))

    # 产品相关方法
    def get_products(self, category: Optional[str] = None, limit: int = 10) -> List[Dict]:
        """获取产品列表"""
        if category:
            sql = "SELECT * FROM products WHERE category = %s AND status = 'active' LIMIT %s"
            return self.execute_query(sql, (category, limit))
        else:
            sql = "SELECT * FROM products WHERE status = 'active' LIMIT %s"
            return self.execute_query(sql, (limit,))

    def search_products(self, keyword: str, limit: int = 10) -> List[Dict]:
        """搜索产品"""
        sql = """
            SELECT * FROM products
            WHERE (name LIKE %s OR description LIKE %s)
            AND status = 'active'
            LIMIT %s
        """
        return self.execute_query(sql, (f"%{keyword}%", f"%{keyword}%", limit))

    # 售后工单相关方法
    def create_ticket(self, user_id: int, ticket_type: str, title: str,
                     description: str, priority: str = "medium",
                     order_id: Optional[int] = None) -> int:
        """创建售后工单"""
        # 生成工单编号
        import time
        ticket_no = f"TKT{time.strftime('%Y%m%d')}{str(int(time.time() * 1000) % 10000).zfill(4)}"

        sql = """
            INSERT INTO support_tickets
            (ticket_no, user_id, order_id, ticket_type, title, description, priority, status)
            VALUES (%s, %s, %s, %s, %s, %s, %s, 'open')
        """
        return self.execute_update(sql, (ticket_no, user_id, order_id, ticket_type, title, description, priority))

    # 用户相关方法
    def get_user_by_username(self, username: str) -> Optional[Dict]:
        """根据用户名查询用户"""
        sql = "SELECT * FROM users WHERE username = %s"
        result = self.execute_query(sql, (username,))
        return result[0] if result else None

    # 对话历史相关方法
    def save_chat_message(self, session_id: str, user_id: int, message_type: str,
                         message_content: str, intent_type: Optional[str] = None,
                         confidence: Optional[float] = None) -> int:
        """保存聊天消息"""
        sql = """
            INSERT INTO chat_history
            (session_id, user_id, message_type, message_content, intent_type, confidence)
            VALUES (%s, %s, %s, %s, %s, %s)
        """
        return self.execute_update(sql, (session_id, user_id, message_type, message_content, intent_type, confidence))

    def get_chat_history(self, session_id: str, limit: int = 20) -> List[Dict]:
        """获取聊天历史"""
        sql = """
            SELECT * FROM chat_history
            WHERE session_id = %s
            ORDER BY created_at DESC
            LIMIT %s
        """
        return self.execute_query(sql, (session_id, limit))[::-1]  # 按时间正序返回


# 全局MySQL客户端实例
mysql_client = MySQLClient()