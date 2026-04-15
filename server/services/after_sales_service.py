"""
售后服务服务
处理售后相关业务逻辑
"""
from typing import Dict, Optional
from loguru import logger
from database.mysql_client import mysql_client


class AfterSalesService:
    """售后服务服务"""

    def __init__(self):
        """初始化售后服务服务"""
        pass

    def create_ticket(self, user_id: int, ticket_type: str, title: str,
                     description: str, priority: str = "medium",
                     order_id: Optional[int] = None) -> Optional[str]:
        """
        创建售后工单

        Args:
            user_id: 用户ID
            ticket_type: 工单类型 (refund/exchange/complaint/consultation/other)
            title: 标题
            description: 描述
            priority: 优先级 (low/medium/high/urgent)
            order_id: 关联订单ID

        Returns:
            工单号
        """
        try:
            affected_rows = mysql_client.create_ticket(
                user_id=user_id,
                ticket_type=ticket_type,
                title=title,
                description=description,
                priority=priority,
                order_id=order_id
            )

            if affected_rows > 0:
                logger.info(f"售后工单创建成功，用户ID: {user_id}")
                return f"TKT{ticket_type.upper()}"
            return None
        except Exception as e:
            logger.error(f"创建售后工单失败: {e}")
            return None

    def get_ticket_info(self, ticket_no: str) -> Optional[Dict]:
        """
        查询工单信息

        Args:
            ticket_no: 工单号

        Returns:
            工单信息
        """
        try:
            sql = """
                SELECT t.*, u.username, o.order_no
                FROM support_tickets t
                LEFT JOIN users u ON t.user_id = u.id
                LEFT JOIN orders o ON t.order_id = o.id
                WHERE t.ticket_no = %s
            """
            results = mysql_client.execute_query(sql, (ticket_no,))
            if results:
                return self._format_ticket(results[0])
            return None
        except Exception as e:
            logger.error(f"查询工单失败: {e}")
            return None

    def _format_ticket(self, ticket: Dict) -> Dict:
        """格式化工单信息"""
        status_map = {
            'open': '待处理',
            'processing': '处理中',
            'resolved': '已解决',
            'closed': '已关闭',
            'reopened': '已重开'
        }

        type_map = {
            'refund': '退款',
            'exchange': '换货',
            'complaint': '投诉',
            'consultation': '咨询',
            'other': '其他'
        }

        return {
            'ticket_no': ticket.get('ticket_no'),
            'type': type_map.get(ticket.get('ticket_type'), ticket.get('ticket_type')),
            'title': ticket.get('title'),
            'description': ticket.get('description'),
            'status': status_map.get(ticket.get('status'), ticket.get('status')),
            'priority': ticket.get('priority'),
            'created_at': ticket.get('created_at').strftime('%Y-%m-%d %H:%M:%S') if ticket.get('created_at') else '',
            'order_no': ticket.get('order_no')
        }

    def get_ticket_types(self) -> Dict[str, str]:
        """获取工单类型"""
        return {
            'refund': '退款',
            'exchange': '换货',
            'complaint': '投诉',
            'consultation': '咨询',
            'other': '其他'
        }


# 全局售后服务服务实例
after_sales_service = AfterSalesService()