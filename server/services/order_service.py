"""
订单服务
处理订单相关业务逻辑
"""
from typing import Dict, List, Optional
from loguru import logger
from database.mysql_client import mysql_client


class OrderService:
    """订单服务"""

    def __init__(self):
        """初始化订单服务"""
        pass

    def get_order_by_no(self, order_no: str) -> Optional[Dict]:
        """
        根据订单号查询订单

        Args:
            order_no: 订单号

        Returns:
            订单信息
        """
        try:
            order = mysql_client.get_order(order_no)
            if order:
                return self._format_order(order)
            return None
        except Exception as e:
            logger.error(f"查询订单失败: {e}")
            return None

    def get_orders_by_user(self, user_id: int, limit: int = 10) -> List[Dict]:
        """
        根据用户ID查询订单列表

        Args:
            user_id: 用户ID
            limit: 返回数量

        Returns:
            订单列表
        """
        try:
            orders = mysql_client.get_orders_by_user(user_id, limit)
            return [self._format_order(order) for order in orders]
        except Exception as e:
            logger.error(f"查询用户订单失败: {e}")
            return []

    def _format_order(self, order: Dict) -> Dict:
        """格式化订单信息"""
        status_map = {
            'pending': '待支付',
            'paid': '已支付',
            'shipped': '已发货',
            'delivered': '已送达',
            'cancelled': '已取消',
            'refunded': '已退款'
        }

        return {
            'order_no': order.get('order_no'),
            'status': status_map.get(order.get('order_status'), order.get('order_status')),
            'total_amount': float(order.get('total_amount', 0)),
            'product_name': order.get('product_name'),
            'quantity': order.get('quantity'),
            'order_time': order.get('order_time').strftime('%Y-%m-%d %H:%M:%S') if order.get('order_time') else '',
            'tracking_number': order.get('tracking_number'),
            'shipping_address': order.get('shipping_address')
        }

    def validate_order_no(self, order_no: str) -> bool:
        """
        验证订单号格式

        Args:
            order_no: 订单号

        Returns:
            是否有效
        """
        import re
        # 订单号格式：ORD + 8位日期 + 5位序号
        pattern = r'^ORD\d{8}\d{5}$'
        return bool(re.match(pattern, order_no))


# 全局订单服务实例
order_service = OrderService()