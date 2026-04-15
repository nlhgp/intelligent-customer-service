"""
API测试脚本
"""
import requests
import json

BASE_URL = "http://localhost:8000"


def test_health():
    """测试健康检查"""
    print("测试健康检查...")
    response = requests.get(f"{BASE_URL}/health")
    print(f"状态码: {response.status_code}")
    print(f"响应: {json.dumps(response.json(), ensure_ascii=False, indent=2)}")
    print()


def test_chat():
    """测试聊天接口"""
    print("测试聊天接口...")
    data = {
        "query": "你好，我想查询我的订单",
        "user_id": "test_user",
        "session_id": "test_session"
    }

    response = requests.post(f"{BASE_URL}/api/chat", json=data, stream=True)

    print(f"状态码: {response.status_code}")
    print("流式响应:")

    for chunk in response.iter_content(chunk_size=1024):
        if chunk:
            content = chunk.decode('utf-8')
            print(content, end='', flush=True)

    print("\n")


def test_intent():
    """测试意图识别"""
    print("测试意图识别...")
    data = {
        "query": "我想查询订单号ORD20250115001的状态"
    }

    response = requests.post(f"{BASE_URL}/api/chat/intent", json=data)
    print(f"状态码: {response.status_code}")
    print(f"响应: {json.dumps(response.json(), ensure_ascii=False, indent=2)}")
    print()


def test_order_query():
    """测试订单查询"""
    print("测试订单查询...")
    data = {
        "order_no": "ORD20250115001"
    }

    response = requests.post(f"{BASE_URL}/api/order/query", json=data)
    print(f"状态码: {response.status_code}")
    print(f"响应: {json.dumps(response.json(), ensure_ascii=False, indent=2)}")
    print()


def test_product_search():
    """测试产品搜索"""
    print("测试产品搜索...")
    data = {
        "keyword": "预制菜",
        "limit": 5
    }

    response = requests.post(f"{BASE_URL}/api/product/search", json=data)
    print(f"状态码: {response.status_code}")
    print(f"响应: {json.dumps(response.json(), ensure_ascii=False, indent=2)}")
    print()


def test_knowledge_stats():
    """测试知识库统计"""
    print("测试知识库统计...")
    response = requests.get(f"{BASE_URL}/api/knowledge/stats")
    print(f"状态码: {response.status_code}")
    print(f"响应: {json.dumps(response.json(), ensure_ascii=False, indent=2)}")
    print()


if __name__ == "__main__":
    print("=" * 50)
    print("AI客服后端API测试")
    print("=" * 50)
    print()

    try:
        test_health()
        test_intent()
        test_knowledge_stats()
        test_order_query()
        test_product_search()
        test_chat()

        print("=" * 50)
        print("所有测试完成！")
        print("=" * 50)

    except requests.exceptions.ConnectionError:
        print("错误: 无法连接到服务器，请确保服务已启动")
        print("运行命令: python main.py")
    except Exception as e:
        print(f"错误: {e}")
