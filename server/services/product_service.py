"""
产品服务
处理产品相关业务逻辑
"""
from typing import Dict, List, Optional
from loguru import logger
from database.mysql_client import mysql_client


class ProductService:
    """产品服务"""

    def __init__(self):
        """初始化产品服务"""
        pass

    def get_product(self, product_id: int) -> Optional[Dict]:
        """
        根据产品ID查询产品

        Args:
            product_id: 产品ID

        Returns:
            产品信息
        """
        try:
            products = mysql_client.get_products()
            for product in products:
                if product['id'] == product_id:
                    return self._format_product(product)
            return None
        except Exception as e:
            logger.error(f"查询产品失败: {e}")
            return None

    def search_products(self, keyword: str, limit: int = 10) -> List[Dict]:
        """
        搜索产品

        Args:
            keyword: 关键词
            limit: 返回数量

        Returns:
            产品列表
        """
        try:
            products = mysql_client.search_products(keyword, limit)
            return [self._format_product(product) for product in products]
        except Exception as e:
            logger.error(f"搜索产品失败: {e}")
            return []

    def get_products_by_category(self, category: str, limit: int = 10) -> List[Dict]:
        """
        根据分类查询产品

        Args:
            category: 分类
            limit: 返回数量

        Returns:
            产品列表
        """
        try:
            products = mysql_client.get_products(category, limit)
            return [self._format_product(product) for product in products]
        except Exception as e:
            logger.error(f"查询分类产品失败: {e}")
            return []

    def get_hot_products(self, limit: int = 5) -> List[Dict]:
        """
        获取热门产品

        Args:
            limit: 返回数量

        Returns:
            产品列表
        """
        try:
            products = mysql_client.get_products(limit=limit)
            return [self._format_product(product) for product in products]
        except Exception as e:
            logger.error(f"获取热门产品失败: {e}")
            return []

    def _format_product(self, product: Dict) -> Dict:
        """格式化产品信息"""
        return {
            'id': product.get('id'),
            'product_code': product.get('product_code'),
            'name': product.get('name'),
            'category': product.get('category'),
            'price': float(product.get('price', 0)),
            'description': product.get('description'),
            'stock_quantity': product.get('stock_quantity', 0),
            'status': product.get('status')
        }

    def get_categories(self) -> List[str]:
        """获取所有产品分类"""
        return ['预制菜', '物流设备', '家电', '机械制造']


# 全局产品服务实例
product_service = ProductService()