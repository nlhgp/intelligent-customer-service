"""
意图分类器
识别用户问题的意图类型
"""
from typing import Dict, Optional
from loguru import logger


class IntentClassifier:
    """意图分类器"""

    def __init__(self):
        """初始化意图分类器"""
        self.intent_rules = self._load_intent_rules()

    def _load_intent_rules(self) -> Dict:
        """加载意图规则"""
        return {
            'order_query': {
                'keywords': ['订单', '查单', '查询订单', '订单状态', '物流', '配送', '发货', '收货',
                           'tracking', 'order', 'status'],
                'patterns': ['我的订单', '订单查询', '查一下订单', '物流信息', '发货了吗', '什么时候到'],
                'confidence': 0.8
            },
            'product_query': {
                'keywords': ['产品', '商品', '价格', '规格', '参数', '详情', '功能', '特点',
                           'product', 'price', 'spec'],
                'patterns': ['产品价格', '产品规格', '什么参数', '有什么功能', '产品详情'],
                'confidence': 0.8
            },
            'product_recommend': {
                'keywords': ['推荐', '建议', '有什么', '什么好', '合适', '适合',
                           'recommend', 'suggest'],
                'patterns': ['推荐产品', '有什么推荐', '什么产品好', '适合我的', '给我推荐'],
                'confidence': 0.7
            },
            'after_sales': {
                'keywords': ['售后', '退换', '投诉', '保修', '维修', '退款', '退货', '换货',
                           '问题', '损坏', '故障', 'quality', 'return', 'refund'],
                'patterns': ['要退货', '要退款', '产品坏了', '有问题', '申请售后', '投诉'],
                'confidence': 0.8
            },
            'payment': {
                'keywords': ['支付', '付款', '结算', '发票', 'pay', 'payment', 'invoice'],
                'patterns': ['怎么支付', '支付方式', '开发票', '付款问题'],
                'confidence': 0.8
            },
            'consultation': {
                'keywords': ['咨询', '问题', '如何', '怎么', '为什么', '是什么',
                           'help', 'question', 'how', 'what', 'why'],
                'patterns': ['如何使用', '怎么操作', '为什么', '是什么', '咨询一下'],
                'confidence': 0.6
            },
            'greeting': {
                'keywords': ['你好', '您好', 'hello', 'hi', '在吗'],
                'patterns': ['你好', '您好', '在不在', 'hello', 'hi'],
                'confidence': 0.9
            },
            'farewell': {
                'keywords': ['再见', '拜拜', '谢谢', 'thanks', 'bye'],
                'patterns': ['再见', '拜拜', '谢谢', '感谢'],
                'confidence': 0.9
            }
        }

    def classify(self, query: str) -> Dict:
        """
        分类意图

        Args:
            query: 用户问题

        Returns:
            意图信息字典
            {
                'intent': str,  # 意图类型
                'confidence': float,  # 置信度
                'entities': dict  # 提取的实体
            }
        """
        query_lower = query.lower()

        # 计算每个意图的匹配度
        intent_scores = {}

        for intent_type, rules in self.intent_rules.items():
            score = 0.0
            entities = {}

            # 关键词匹配
            keyword_matches = sum(1 for kw in rules['keywords'] if kw in query_lower)
            if keyword_matches > 0:
                score += (keyword_matches / len(rules['keywords'])) * 0.6

            # 模式匹配
            pattern_matches = sum(1 for pattern in rules['patterns'] if pattern in query_lower)
            if pattern_matches > 0:
                score += (pattern_matches / len(rules['patterns'])) * 0.4

            # 提取实体
            entities = self._extract_entities(query, intent_type)

            if score > 0:
                intent_scores[intent_type] = {
                    'score': score,
                    'confidence': min(score * rules['confidence'], 1.0),
                    'entities': entities
                }

        # 选择最高分的意图
        if intent_scores:
            best_intent = max(intent_scores.items(), key=lambda x: x[1]['score'])
            return {
                'intent': best_intent[0],
                'confidence': best_intent[1]['confidence'],
                'entities': best_intent[1]['entities']
            }
        else:
            return {
                'intent': 'general',
                'confidence': 0.5,
                'entities': {}
            }

    def _extract_entities(self, query: str, intent_type: str) -> Dict:
        """
        提取实体

        Args:
            query: 用户问题
            intent_type: 意图类型

        Returns:
            实体字典
        """
        entities = {}

        if intent_type == 'order_query':
            # 提取订单号
            import re
            order_pattern = r'(?:订单|order)[\s:：]*(?:号|no)?[\s:：]*([A-Za-z0-9]+)'
            order_match = re.search(order_pattern, query, re.IGNORECASE)
            if order_match:
                entities['order_no'] = order_match.group(1)

            # 提取手机号
            phone_pattern = r'1[3-9]\d{9}'
            phone_match = re.search(phone_pattern, query)
            if phone_match:
                entities['phone'] = phone_match.group()

        elif intent_type == 'product_query':
            # 提取产品名称
            product_keywords = ['产品', '商品', '这个', '那个']
            for kw in product_keywords:
                if kw in query:
                    idx = query.find(kw)
                    entities['product_name'] = query[idx + len(kw):].strip()
                    break

        return entities

    def get_intent_description(self, intent_type: str) -> str:
        """获取意图描述"""
        descriptions = {
            'order_query': '订单查询',
            'product_query': '产品咨询',
            'product_recommend': '产品推荐',
            'after_sales': '售后服务',
            'payment': '支付问题',
            'consultation': '一般咨询',
            'greeting': '问候',
            'farewell': '告别',
            'general': '通用问答'
        }
        return descriptions.get(intent_type, '未知意图')


# 全局意图分类器实例
intent_classifier = IntentClassifier()