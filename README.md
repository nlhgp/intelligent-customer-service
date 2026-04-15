# 宿州市企业客服大模型 (RAG + Agent)

> 基于RAG和Agent技术的智能客服系统，专为预制菜、物流、家电、机械制造等行业设计

## 📋 项目简介

宿州市企业客服大模型是一个智能客服系统，结合了RAG（检索增强生成）和Agent（智能体）技术，能够自动回复客户咨询、处理订单查询、售后服务、产品推荐等业务。

### 核心功能

- ✅ **自动回复客户咨询**：基于知识库的智能问答
- ✅ **订单查询**：查询订单状态、物流信息
- ✅ **售后服务**：退货、换货、投诉处理
- ✅ **产品推荐**：根据需求推荐合适产品
- ✅ **支付问题处理**：支付方式、发票等咨询
- ✅ **流式响应**：实时显示生成内容，提升用户体验

### 项目价值

- 💰 降低企业客服成本
- 😊 提升客户满意度
- 🕐 24小时不间断服务
- 📚 统一知识管理

## 🛠️ 技术栈

### 前端
- **语言**：C++
- **框架**：Qt 6.5.3
- **模块**：QtWidgets, QtNetwork, QtSql

### 后端
- **语言**：Python 3.13.5
- **框架**：FastAPI
- **异步支持**：AsyncIO

### 数据存储
- **向量数据库**：ChromaDB
- **关系数据库**：MySQL 8.0
- **嵌入模型**：all-MiniLM-L6-v2

### 大语言模型
- **模型**：DeepSeek-chat
- **API**：OpenAI兼容接口

### RAG技术
- **LangChain**：用于RAG管道构建
- **文档解析**：支持PDF、DOCX、HTML、TXT
- **混合检索**：向量检索 + 关键词检索

### Agent技术
- **意图分类**：8种预定义意图类型
- **实体提取**：订单号、手机号、产品名称
- **任务编排**：基于意图的路由处理

## 🚀 快速开始

### 环境要求

- **操作系统**：Windows 10/11 或 Ubuntu 20.04+
- **Python**：3.10+
- **Qt**：6.5.3
- **MySQL**：8.0
- **内存**：≥8GB
- **磁盘**：≥10GB

### 安装步骤

#### 1. 克隆项目

```bash
git clone <repository-url>
cd AI_chat
```

#### 2. 配置Python环境

```bash
cd server
pip install -r requirements.txt
```

#### 3. 配置环境变量

复制 `server/.env.example` 到 `server/.env`，并修改配置：

```env
# MySQL配置
MYSQL_HOST=localhost
MYSQL_PORT=3306
MYSQL_USER=root
MYSQL_PASSWORD=your_password
MYSQL_DATABASE=ai_customer_service

# DeepSeek API配置
OPENAI_API_KEY=sk-your-api-key
OPENAI_BASE_URL=https://api.deepseek.com/v1
OPENAI_MODEL=deepseek-chat

# RAG配置
CHUNK_SIZE=800
CHUNK_OVERLAP=150
TOP_K=5
SIMILARITY_THRESHOLD=0.0
MAX_CONTEXT_LENGTH=4000

# LLM配置
MAX_TOKENS=2000
TEMPERATURE=0.7
STREAM=true
```

#### 4. 初始化数据库

```bash
mysql -u root -p < database_init.txt
```

#### 5. 同步知识库

```bash
cd server
python sync_knowledge.py
```

#### 6. 启动后端服务

```bash
cd server
python main.py
```

服务将在 `http://localhost:8000` 启动

#### 7. 启动前端应用

```bash
# Windows
rebuild.bat
cd build/Desktop_Qt_6_5_3_MSVC2019_64bit-Debug
AI_chat.exe

# Linux/Mac
qmake AI_chat.pro
make
./AI_chat
```

## 📂 项目结构

```
AI_chat/
├── server/                      # Python后端
│   ├── agent/                   # Agent系统
│   │   ├── intent_classifier.py # 意图分类器
│   │   └── task_orchestrator.py # 任务编排器
│   ├── api/                     # API接口
│   │   └── routes.py            # 路由定义
│   ├── rag/                     # RAG系统
│   │   ├── document_manager.py  # 文档管理器
│   │   ├── vector_store.py      # 向量存储器
│   │   ├── retrieval_engine.py  # 检索引擎
│   │   └── generation_engine.py # 生成引擎
│   ├── database/                # 数据库客户端
│   │   ├── chroma_client.py     # ChromaDB客户端
│   │   └── mysql_client.py      # MySQL客户端
│   ├── services/                # 业务服务
│   │   ├── after_sales_service.py
│   │   ├── order_service.py
│   │   └── product_service.py
│   ├── models/                  # 数据模型
│   ├── scripts/                 # 工具脚本
│   ├── config.py                # 配置管理
│   └── main.py                  # 应用入口
│
├── src/                         # C++源码
│   ├── widgets/                 # UI组件
│   │   └── ListItemWidgets.cpp  # 聊天组件
│   └── utils/                   # 工具函数
│       └── promitbuilder.cpp
│
├── resources/                   # 资源文件
│   ├── images/                  # 图片资源
│   └── ui/                      # UI文件
│       └── mainwindow.ui
│
├── build/                       # 编译输出
├── database_init.txt            # 数据库初始化脚本
├── AI_chat.pro                  # Qt项目文件
├── main.cpp                     # 主程序入口
├── mainwindow.cpp               # 主窗口实现
└── README.md                    # 本文档
```

## 🔧 配置说明

### 后端配置

主要配置文件：`server/config.py`

| 配置项 | 默认值 | 说明 |
|--------|--------|------|
| `chunk_size` | 800 | 文档分块大小 |
| `chunk_overlap` | 150 | 分块重叠大小 |
| `top_k` | 5 | 检索返回数量 |
| `similarity_threshold` | 0.0 | 相似度阈值 |
| `max_context_length` | 4000 | 最大上下文长度 |
| `max_tokens` | 2000 | LLM最大生成token数 |
| `temperature` | 0.7 | LLM温度参数 |
| `stream` | true | 是否启用流式响应 |

### 前端配置

前端配置在 `mainwindow.cpp` 中设置：

```cpp
// 后端API地址
const QString API_URL = "http://localhost:8000";
```

## 📖 使用指南

### 基本使用

1. **启动应用**：运行前端和后端服务
2. **输入问题**：在聊天框中输入问题
3. **查看回答**：系统会实时返回回答
4. **查看来源**：RAG检索会显示知识来源

### 支持的查询类型

#### 1. 产品咨询
```
你们的红烧肉预制菜多少钱？
这个产品的规格是什么？
```

#### 2. 订单查询
```
查询订单ORD123456的状态
我的订单什么时候发货？
```

#### 3. 售后服务
```
我想退货，怎么办？
产品有质量问题怎么投诉？
```

#### 4. 支付问题
```
支持哪些支付方式？
怎么开发票？
```

#### 5. 产品推荐
```
有什么推荐的产品？
适合家庭聚餐的菜品有哪些？
```

### 知识库管理

#### 上传文档

使用API上传知识库文档：

```bash
POST /api/knowledge/upload
Content-Type: multipart/form-data

{
  "file": <document>,
  "category": "产品说明",
  "industry": "预制菜"
}
```

#### 查看知识库

```bash
GET /api/knowledge/list
```

#### 删除文档

```bash
DELETE /api/knowledge/{id}
```

## 🔌 API接口

### 聊天接口

```http
POST /api/chat
Content-Type: application/json

{
  "query": "你们的退货政策是什么？",
  "user_id": 1,
  "session_id": "session_123",
  "chat_history": []
}
```

**响应**（流式）：
```json
{"type": "intent", "intent": "consultation", "confidence": 0.85}
{"type": "sources", "sources": ["退货政策", "售后说明"]}
{"type": "response", "content": "您好！关于退货政策"}
{"type": "response", "content": "，我们支持七天无理由退货"}
...
```

### 其他接口

- `GET /api/orders/{order_no}` - 查询订单
- `GET /api/products/search` - 搜索产品
- `GET /api/knowledge/list` - 获取知识库列表
- `POST /api/knowledge/upload` - 上传文档
- `DELETE /api/knowledge/{id}` - 删除文档

详细API文档请访问：`http://localhost:8000/docs`

## 🎯 系统架构

### 整体架构

```
┌─────────────────────────────────────────────────────────────┐
│                        Qt前端                                │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────────────┐  │
│  │ 聊天界面     │  │ 订单查询     │  │ 产品展示             │  │
│  └──────┬──────┘  └──────┬──────┘  └──────────┬──────────┘  │
│         └─────────────────┴────────────────────┘            │
│                            │                                 │
│                    HTTP REST API                            │
└────────────────────────────┼─────────────────────────────────┘
                             │
┌────────────────────────────┼─────────────────────────────────┐
│                    Python后端                               │
│         ┌─────────────────────────────────┐                  │
│         │        FastAPI Routes          │                  │
│         └─────────────────────────────────┘                  │
│                    │                                          │
│    ┌───────────────┼───────────────┐                          │
│    │               │               │                          │
│ ┌──┴───┐       ┌──┴───┐       ┌──┴───┐                        │
│ │Agent │       │ RAG  │       │MySQL │                        │
│ │System│       │System│       │Client│                        │
│ └──┬───┘       └──┬───┘       └──┬───┘                        │
│    │               │               │                          │
│ ┌──┴───┐       ┌──┴───┐       ┌──┴───┐                        │
│ │Intent│       │Vector│       │Orders│                        │
│ │Classifier    │Store │       │Products│                      │
│ │Task  │       │RAG   │       │Support│                      │
│ │Orchestrator  │Engine│       │Tickets│                      │
│ └──────┘       └──────┘       └──────┘                        │
│                    │                                          │
│            ┌───────┴───────┐                                   │
│            │   ChromaDB    │                                   │
│            │ (知识库向量)   │                                   │
│            └───────────────┘                                   │
└───────────────────────────────────────────────────────────────┘
                             │
                    DeepSeek API
```

### RAG流程

```
用户问题
   │
   ▼
文档管理器（解析、清洗、分块）
   │
   ▼
向量存储器（生成嵌入）
   │
   ▼
检索引擎（向量检索 + 关键词检索）
   │
   ▼
重排序（多维度评分）
   │
   ▼
生成引擎（构建Prompt）
   │
   ▼
DeepSeek API（生成回答）
   │
   ▼
流式返回结果
```

### Agent流程

```
用户问题
   │
   ▼
意图分类器（识别意图 + 提取实体）
   │
   ▼
任务编排器（路由到对应处理器）
   │
   ├─ 订单查询 → MySQL查询
   ├─ 产品咨询 → MySQL查询
   ├─ 售后服务 → 固定回答
   ├─ 支付问题 → 固定回答
   └─ 一般咨询 → RAG检索
   │
   ▼
生成引擎（流式生成）
   │
   ▼
返回结果
```

## 📚 相关文档

- **[RAG与Agent实现文档](./RAG_AGENT_IMPLEMENTATION.md)** - 详细的技术实现说明
- **[数据库设计](./database_init.txt)** - 数据库表结构和示例数据

## 🐛 常见问题

### Q1: 后端启动失败怎么办？

**A**: 检查以下几点：
1. Python版本是否为3.10+
2. 依赖包是否安装完整
3. MySQL服务是否启动
4. 环境变量配置是否正确

### Q2: 检索结果不准确？

**A**: 可以尝试：
1. 调整`similarity_threshold`参数
2. 添加更多相关知识库文档
3. 优化文档分块策略
4. 检查embedding模型是否正确

### Q3: 如何添加新的意图类型？

**A**:
1. 在`server/agent/intent_classifier.py`中添加意图规则
2. 在`server/agent/task_orchestrator.py`中添加处理函数
3. 重启后端服务

### Q4: 前端无法连接后端？

**A**:
1. 检查后端是否启动（http://localhost:8000）
2. 检查API地址配置
3. 检查防火墙设置
4. 查看后端日志

## 🔮 未来规划

- [ ] 支持多模态输入（图片、语音）
- [ ] 支持多语言
- [ ] 增加情感分析
- [ ] 优化检索算法
- [ ] 支持知识图谱
- [ ] 增加对话管理
- [ ] 性能优化
- [ ] Docker部署支持

## 📄 许可证

本项目仅用于教学和学习目的。

## 👥 贡献者

- iFlow CLI - 项目开发

## 📮 联系方式

如有问题或建议，请提交Issue。

---

**项目版本**：v1.0  
**最后更新**：2026年4月15日