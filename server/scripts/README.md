# 项目整理说明

## 目录结构

```
server/
├── main.py                 # FastAPI主程序
├── config.py               # 配置文件
├── .env                    # 环境变量
├── requirements.txt        # Python依赖
├── requirements_conda.txt  # Conda依赖
├── scripts/                # 工具和调试脚本
│   ├── sync_knowledge.py   # 同步知识库到向量库
│   ├── reset_chroma.py     # 重置ChromaDB集合
│   ├── force_reset.py      # 强制重置ChromaDB集合
│   ├── test_api.py         # API测试脚本
│   ├── debug_retrieval.py  # 检索调试脚本
│   ├── debug_detailed.py   # 详细调试脚本
│   └── check_similarity.py # 相似度检查脚本
├── agent/                  # Agent智能层
├── api/                    # API路由
├── database/               # 数据库客户端
├── models/                 # 数据模型
├── rag/                    # RAG核心模块
├── services/               # 业务服务
├── data/                   # 数据存储
├── logs/                   # 日志文件
└── uploads/                # 上传文件
```

## 脚本说明

### 主要脚本 (在根目录)
- `main.py`: FastAPI应用主入口

### 工具脚本 (在scripts目录)
- `sync_knowledge.py`: 从MySQL同步知识库到ChromaDB向量库
- `reset_chroma.py`: 重置ChromaDB集合
- `force_reset.py`: 强制删除并重建ChromaDB集合
- `test_api.py`: 测试API接口
- `debug_retrieval.py`: 调试RAG检索功能
- `debug_detailed.py`: 详细调试检索过程
- `check_similarity.py`: 检查相似度阈值

## 使用方法

### 启动服务
```bash
python main.py
```

### 使用工具脚本
```bash
# 进入scripts目录
cd scripts

# 同步知识库
python sync_knowledge.py

# 重置向量库
python force_reset.py

# 测试API
python test_api.py
```

### 从根目录运行工具脚本
```bash
python scripts/sync_knowledge.py
python scripts/force_reset.py
python scripts/test_api.py
```