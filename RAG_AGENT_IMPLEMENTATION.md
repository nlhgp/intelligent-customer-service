# 宿州市企业客服大模型 - RAG与Agent实现文档

## 目录
- [项目概述](#项目概述)
- [系统架构](#系统架构)
- [RAG系统实现](#rag系统实现)
- [Agent系统实现](#agent系统实现)
- [数据流与处理流程](#数据流与处理流程)
- [技术栈与依赖](#技术栈与依赖)
- [部署与配置](#部署与配置)

---

## 项目概述

### 项目背景
宿州市企业客服大模型是一个基于RAG（检索增强生成）和Agent（智能体）技术的智能客服系统，专为预制菜企业、物流企业、家电企业、机械制造等行业设计。

### 核心功能
- **自动回复客户咨询**：基于知识库的智能问答
- **订单查询**：查询订单状态、物流信息
- **售后服务**：退货、换货、投诉处理
- **产品推荐**：根据需求推荐合适产品
- **支付问题处理**：支付方式、发票等咨询

### 项目价值
- 降低企业客服成本
- 提升客户满意度
- 24小时不间断服务
- 统一知识管理

### 技术架构
- **前端**：C++/Qt 6.5.3（桌面应用）
- **后端**：Python 3.13.5 + FastAPI
- **大模型**：DeepSeek-chat
- **向量数据库**：ChromaDB + all-MiniLM-L6-v2
- **关系数据库**：MySQL 8.0
- **通信协议**：HTTP REST API + 流式响应

---

## 系统架构

### 整体架构图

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
                    (LLM生成)
```

### 模块划分

#### 1. 前端模块（C++/Qt）
- `mainwindow.cpp/h`：主窗口
- `src/widgets/ListItemWidgets.cpp/h`：UI组件
- `src/utils/promitbuilder.cpp/h`：工具函数

#### 2. 后端模块（Python）
- `server/main.py`：FastAPI应用入口
- `server/api/routes.py`：API路由定义
- `server/config.py`：配置管理
- `server/rag/`：RAG系统
- `server/agent/`：Agent系统
- `server/database/`：数据库客户端
- `server/services/`：业务服务

#### 3. 数据存储
- `MySQL`：结构化数据（用户、订单、产品、知识库）
- `ChromaDB`：向量数据（文档嵌入）

---

## RAG系统实现

### 1. 文档管理器 (Document Manager)

**文件路径**：`server/rag/document_manager.py`

#### 功能概述
文档管理器负责文档的解析、清洗、分块和预处理，是RAG系统的数据入口。

#### 核心方法

##### 1.1 文档解析
```python
def parse_document(self, file_path: str) -> Optional[str]:
    """解析文档内容"""
    file_ext = Path(file_path).suffix.lower()

    if file_ext == '.txt':
        return self._parse_txt(file_path)
    elif file_ext == '.pdf':
        return self._parse_pdf(file_path)
    elif file_ext == '.docx':
        return self._parse_docx(file_path)
    elif file_ext in ['.html', '.htm']:
        return self._parse_html(file_path)
```

**支持的格式**：
- TXT：纯文本文件
- PDF：使用`pypdf`库解析
- DOCX：使用`python-docx`库解析
- HTML/HTM：使用`BeautifulSoup`提取文本
- MD：Markdown文件（按TXT处理）

##### 1.2 文本清洗
```python
def clean_text(self, text: str) -> str:
    """清洗文本"""
    # 移除多余空白字符
    text = re.sub(r'\s+', ' ', text)
    
    # 移除特殊字符（保留中文、英文、数字、标点）
    text = re.sub(r'[^\u4e00-\u9fa5a-zA-Z0-9\s，。！？、；：""''（）《》【】]', '', text)
    
    # 移除连续空行
    text = re.sub(r'\n\s*\n', '\n\n', text)
    
    return text.strip()
```

**清洗策略**：
- 合并连续空白字符
- 保留中文、英文、数字和常用标点
- 移除无用的特殊符号
- 标准化换行

##### 1.3 文档分块
```python
def chunk_document(self, text: str, chunk_size: int = 800, overlap: int = 150,
                  strategy: str = 'semantic') -> List[str]:
    """文档分块"""
    if strategy == 'semantic':
        return self._semantic_chunk(text, chunk_size, overlap)
    else:
        return self._fixed_chunk(text, chunk_size, overlap)
```

**分块策略**：

1. **语义分块（semantic）**：
   - 按段落分割
   - 保持语义完整性
   - 优先在句号处分割
   - 适合长文档

2. **固定长度分块（fixed）**：
   - 按字符数分割
   - 固定重叠长度
   - 简单高效
   - 适合短文档

**参数说明**：
- `chunk_size`：分块大小（默认800字符）
- `overlap`：块间重叠（默认150字符）
- `strategy`：分块策略（semantic/fixed）

##### 1.4 元数据提取
```python
def extract_metadata(self, file_path: str, category: str, industry: str,
                    title: Optional[str] = None) -> Dict:
    """提取文档元数据"""
    return {
        "file_name": file_name,
        "file_path": file_path,
        "category": category,
        "industry": industry,
        "title": title or file_name,
        "chunk_count": 0,
        "created_at": None
    }
```

**元数据字段**：
- `file_name`：文件名
- `file_path`：文件路径
- `category`：分类（如：产品说明、售后政策）
- `industry`：行业（如：预制菜、物流）
- `title`：文档标题
- `chunk_count`：分块数量

##### 1.5 完整处理流程
```python
def process_document(self, file_path: str, category: str, industry: str,
                    chunk_size: int = 800, overlap: int = 150) -> Tuple[List[str], Dict]:
    """处理文档：解析 -> 清洗 -> 分块 -> 提取元数据"""
    # 1. 解析文档
    text = self.parse_document(file_path)
    
    # 2. 清洗文本
    text = self.clean_text(text)
    
    # 3. 分块
    chunks = self.chunk_document(text, chunk_size, overlap)
    
    # 4. 提取元数据
    metadata = self.extract_metadata(file_path, category, industry)
    metadata['chunk_count'] = len(chunks)
    
    return chunks, metadata
```

**处理流程**：
1. 解析文档内容
2. 清洗文本
3. 智能分块
4. 提取元数据
5. 返回分块列表和元数据

---

### 2. 向量存储器 (Vector Store)

**文件路径**：`server/rag/vector_store.py`

#### 功能概述
向量存储器负责文本向量化、向量数据库操作和知识库管理。

#### 核心组件

##### 2.1 嵌入模型初始化
```python
def _init_embedding(self):
    """初始化embedding函数"""
    try:
        # 使用ChromaDB内置的DefaultEmbeddingFunction（基于all-MiniLM-L6-v2）
        self.embedding_function = embedding_functions.DefaultEmbeddingFunction()
        self.embedding_model = 'all-MiniLM-L6-v2'
        logger.info("使用ChromaDB内置embedding模型: all-MiniLM-L6-v2")
    except Exception as e:
        logger.error(f"embedding模型初始化失败: {e}")
```

**技术选型**：
- **模型**：all-MiniLM-L6-v2（Sentence Transformers）
- **维度**：384维
- **优势**：
  - 轻量级（~80MB）
  - 支持中英文
  - 无需API调用
  - 本地运行，速度快

##### 2.2 向量生成
```python
def generate_embeddings(self, texts: List[str]) -> Optional[List[List[float]]]:
    """生成文本向量"""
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
```

**关键处理**：
- 类型转换：numpy数组 → Python原生float
- 批量处理：一次可处理多个文本
- 错误处理：完善的异常捕获

##### 2.3 文档添加
```python
def add_documents(self, chunks: List[str], metadata: Dict) -> bool:
    """添加文档到向量库"""
    try:
        # 1. 生成向量
        embeddings = self.generate_embeddings(chunks)
        if not embeddings:
            return False

        # 2. 生成唯一ID
        doc_id_prefix = hashlib.md5(metadata['file_name'].encode()).hexdigest()[:8]
        ids = [f"{doc_id_prefix}_{i}" for i in range(len(chunks))]

        # 3. 为每个分块添加元数据
        metadatas = []
        for i, chunk in enumerate(chunks):
            chunk_metadata = metadata.copy()
            chunk_metadata['chunk_index'] = i
            chunk_metadata['chunk_text'] = chunk[:200]  # 保存前200字符用于预览
            metadatas.append(chunk_metadata)

        # 4. 添加到ChromaDB
        success = chroma_client.add_documents(
            documents=chunks,
            metadatas=metadatas,
            ids=ids,
            embeddings=embeddings
        )

        # 5. 保存到MySQL
        if success:
            self._save_to_mysql(chunks, metadata)

        return success
    except Exception as e:
        logger.error(f"添加文档失败: {e}")
        return False
```

**存储流程**：
1. 生成向量嵌入
2. 生成唯一ID（基于文件名MD5）
3. 添加分块元数据
4. 存储到ChromaDB
5. 同步到MySQL（用于关键词检索）

##### 2.4 向量检索
```python
def search(self, query: str, top_k: int = 5, filters: Optional[Dict] = None) -> List[Dict]:
    """向量检索"""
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
```

**检索结果格式**：
```python
{
    'content': '文档内容',
    'metadata': {
        'title': '文档标题',
        'category': '分类',
        'industry': '行业'
    },
    'distance': 0.3,  # 欧氏距离
    'similarity': 0.7  # 相似度 = 1 - distance
}
```

##### 2.5 文档删除
```python
def delete_by_file(self, file_name: str) -> bool:
    """根据文件名删除文档"""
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
```

---

### 3. 检索引擎 (Retrieval Engine)

**文件路径**：`server/rag/retrieval_engine.py`

#### 功能概述
检索引擎负责RAG系统的核心检索逻辑，包括向量检索、关键词检索、结果重排序等。

#### 核心方法

##### 3.1 混合检索
```python
def retrieve(self, query: str, filters: Optional[Dict] = None) -> List[Dict]:
    """检索相关文档"""
    try:
        # 1. 向量检索
        vector_results = vector_store.search(query, self.top_k, filters)

        # 2. 临时禁用相似度过滤，直接使用所有检索结果
        filtered_results = vector_results

        # 3. 如果向量检索结果不足，补充关键词检索
        if len(filtered_results) < self.top_k:
            keyword_results = self._keyword_search(query, filters)
            # 合并结果并去重
            filtered_results = self._merge_results(filtered_results, keyword_results)

        # 4. 重排序
        ranked_results = self._rerank(query, filtered_results)

        # 5. 限制返回数量
        return ranked_results[:self.top_k]
    except Exception as e:
        logger.error(f"检索失败: {e}")
        return []
```

**检索策略**：
1. **主检索**：向量相似度检索
2. **补充检索**：关键词检索（当向量结果不足时）
3. **结果合并**：去重合并两种检索结果
4. **重排序**：多维度评分排序
5. **结果过滤**：返回Top-K结果

##### 3.2 关键词检索
```python
def _keyword_search(self, query: str, filters: Optional[Dict] = None) -> List[Dict]:
    """关键词检索（MySQL）"""
    try:
        category = filters.get('category') if filters else None

        # 提取关键词
        keywords = self._extract_keywords(query)

        # 查询MySQL
        results = mysql_client.get_knowledge(
            keywords=keywords,
            category=category,
            limit=self.top_k
        )

        # 格式化结果
        formatted_results = []
        for result in results:
            formatted_results.append({
                'content': result['content'],
                'metadata': {
                    'title': result['title'],
                    'category': result['category'],
                    'industry': result['industry']
                },
                'similarity': 0.6,  # 关键词匹配默认相似度
                'source': 'mysql'
            })

        return formatted_results
    except Exception as e:
        logger.error(f"关键词检索失败: {e}")
        return []
```

**关键词提取**：
```python
def _extract_keywords(self, text: str) -> str:
    """提取关键词"""
    try:
        import jieba
        words = jieba.cut(text)
        keywords = [word for word in words if len(word) >= 2]
        return " ".join(keywords[:5])  # 取前5个关键词
    except ImportError:
        return text
```

##### 3.3 结果重排序
```python
def _rerank(self, query: str, results: List[Dict]) -> List[Dict]:
    """重排序检索结果"""
    if not results:
        return results

    # 多维度评分
    for result in results:
        score = 0

        # 1. 相似度评分（权重0.4）
        score += result['similarity'] * 0.4

        # 2. 标题匹配度（权重0.3）
        if 'metadata' in result and 'title' in result['metadata']:
            title_match = self._calculate_match(query, result['metadata']['title'])
            score += title_match * 0.3

        # 3. 内容长度评分（权重0.2）
        content_length = len(result['content'])
        length_score = min(content_length / 1000, 1.0)  # 标准化到0-1
        score += length_score * 0.2

        # 4. 来源评分（权重0.1）
        if result.get('source') == 'mysql':
            score += 0.1  # 优先返回MySQL中确认的知识

        result['score'] = score

    # 按分数排序
    ranked = sorted(results, key=lambda x: x['score'], reverse=True)

    return ranked
```

**评分维度**：
| 维度 | 权重 | 说明 |
|------|------|------|
| 相似度 | 0.4 | 向量相似度 |
| 标题匹配 | 0.3 | 查询词与标题的匹配度 |
| 内容长度 | 0.2 | 内容长度（越长越好） |
| 来源 | 0.1 | MySQL来源优先 |

##### 3.4 上下文格式化
```python
def format_context(self, results: List[Dict]) -> str:
    """格式化上下文"""
    if not results:
        return "未找到相关信息。"

    context_parts = []

    for i, result in enumerate(results):
        metadata = result.get('metadata', {})
        title = metadata.get('title', f'参考文档{i+1}')
        content = result['content']

        # 截断过长的内容
        if len(content) > 500:
            content = content[:500] + "..."

        context_parts.append(f"【{title}】\n{content}")

    return "\n\n".join(context_parts)
```

**格式化示例**：
```
【退货政策】
支持7天无理由退货，商品需保持原包装完好。退货流程...

【保修说明】
产品提供一年质保，非人为损坏可免费维修。质保期内...

【投诉流程】
提供订单号或产品编号，我们会在24小时内响应...
```

---

### 4. 生成引擎 (Generation Engine)

**文件路径**：`server/rag/generation_engine.py`

#### 功能概述
生成引擎负责构建Prompt、调用DeepSeek API、生成流式响应。

#### 核心方法

##### 4.1 Prompt构建
```python
def build_prompt(self, query: str, context: str, chat_history: Optional[List[Dict]] = None,
                system_instruction: Optional[str] = None) -> str:
    """构建Prompt"""
    # 系统提示
    if not system_instruction:
        system_instruction = """你是宿州市企业客服大模型助手，专门为预制菜、物流、家电、机械制造等行业提供智能客服服务。

你的职责：
1. 根据提供的知识库内容回答用户问题
2. 如果知识库中没有相关信息，诚实地告知用户
3. 保持专业、友好的语气
4. 回答要准确、具体，避免模糊
5. 需要查询订单/售后时，引导用户提供必要信息

注意事项：
- 只基于提供的上下文回答，不要编造信息
- 如果不确定，建议用户联系人工客服
- 保持回答简洁明了，避免冗长"""

    # 构建对话历史
    history_text = ""
    if chat_history:
        history_text = "\n\n历史对话：\n"
        for msg in chat_history[-5:]:  # 只保留最近5轮对话
            role = "用户" if msg.get('role') == 'user' else "助手"
            history_text += f"{role}: {msg.get('content', '')}\n"

    # 构建完整Prompt
    prompt = f"""{system_instruction}

相关知识：
{context}
{history_text}

用户问题：{query}

请基于以上信息回答用户问题。"""

    return prompt
```

**Prompt结构**：
```
[系统指令]

相关知识：
[检索到的上下文]

历史对话：
[最近5轮对话]

用户问题：[当前问题]

请基于以上信息回答用户问题。
```

##### 4.2 非流式生成
```python
def generate(self, query: str, context: str, chat_history: Optional[List[Dict]] = None,
            system_instruction: Optional[str] = None) -> Optional[str]:
    """生成回答（非流式）"""
    try:
        # 构建Prompt
        prompt = self.build_prompt(query, context, chat_history, system_instruction)

        # 构建消息列表
        messages = [
            {"role": "system", "content": "你是一个专业的客服助手。"},
            {"role": "user", "content": prompt}
        ]

        # 调用LLM
        response = self.client.chat.completions.create(
            model=self.model,
            messages=messages,
            max_tokens=self.max_tokens,
            temperature=self.temperature,
            stream=False
        )

        answer = response.choices[0].message.content
        return answer
    except Exception as e:
        logger.error(f"生成回答失败: {e}")
        return None
```

##### 4.3 流式生成
```python
async def generate_stream(self, query: str, context: str,
                         chat_history: Optional[List[Dict]] = None,
                         system_instruction: Optional[str] = None) -> AsyncGenerator[str, None]:
    """生成回答（流式）"""
    try:
        # 构建Prompt
        prompt = self.build_prompt(query, context, chat_history, system_instruction)

        # 构建消息列表
        messages = [
            {"role": "system", "content": "你是一个专业的客服助手。"},
            {"role": "user", "content": prompt}
        ]

        # 调用LLM（流式）
        stream = await self.async_client.chat.completions.create(
            model=self.model,
            messages=messages,
            max_tokens=self.max_tokens,
            temperature=self.temperature,
            stream=True
        )

        # 逐块返回
        async for chunk in stream:
            if chunk.choices and chunk.choices[0].delta.content:
                yield chunk.choices[0].delta.content
    except Exception as e:
        logger.error(f"流式生成失败: {e}")
        yield "抱歉，生成回答时出现错误，请稍后再试。"
```

**流式响应优势**：
- 实时显示生成内容
- 提升用户体验
- 减少等待时间
- 支持长文本生成

---

## Agent系统实现

### 1. 意图分类器 (Intent Classifier)

**文件路径**：`server/agent/intent_classifier.py`

#### 功能概述
意图分类器负责识别用户查询的意图类型，支持8种预定义意图。

#### 意图类型定义

| 意图类型 | 描述 | 关键词示例 | 置信度 |
|---------|------|-----------|--------|
| order_query | 订单查询 | 订单、查单、物流、配送 | 0.8 |
| product_query | 产品咨询 | 产品、商品、价格、规格 | 0.8 |
| product_recommend | 产品推荐 | 推荐、建议、有什么 | 0.7 |
| after_sales | 售后服务 | 售后、退换、投诉、保修 | 0.8 |
| payment | 支付问题 | 支付、付款、发票 | 0.8 |
| consultation | 一般咨询 | 咨询、问题、如何、怎么 | 0.6 |
| greeting | 问候 | 你好、您好、hello | 0.9 |
| farewell | 告别 | 再见、拜拜、谢谢 | 0.9 |

#### 核心方法

##### 1.1 意图分类
```python
def classify(self, query: str) -> Dict:
    """分类意图"""
    query_lower = query.lower()

    # 计算每个意图的匹配度
    intent_scores = {}

    for intent_type, rules in self.intent_rules.items():
        score = 0.0
        entities = {}

        # 关键词匹配（权重0.6）
        keyword_matches = sum(1 for kw in rules['keywords'] if kw in query_lower)
        if keyword_matches > 0:
            score += (keyword_matches / len(rules['keywords'])) * 0.6

        # 模式匹配（权重0.4）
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
```

**评分机制**：
- **关键词匹配**：0.6权重
- **模式匹配**：0.4权重
- **置信度调整**：基于意图类型的置信度系数

##### 1.2 实体提取
```python
def _extract_entities(self, query: str, intent_type: str) -> Dict:
    """提取实体"""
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
```

**提取的实体**：
- 订单号：如"ORD123456"
- 手机号：如"13800138000"
- 产品名称：如"红烧肉预制菜"

---

### 2. 任务编排器 (Task Orchestrator)

**文件路径**：`server/agent/task_orchestrator.py`

#### 功能概述
任务编排器负责根据意图分类结果，选择合适的处理流程，协调各个组件完成用户请求。

#### 核心方法

##### 2.1 主处理流程
```python
async def process(self, query: str, user_id: str, session_id: str,
                 chat_history: Optional[List[Dict]] = None) -> AsyncGenerator[Dict, None]:
    """处理用户请求"""
    try:
        # 1. 意图识别
        intent_result = self.intent_classifier.classify(query)
        intent = intent_result['intent']
        confidence = intent_result['confidence']
        entities = intent_result.get('entities', {})

        logger.info(f"意图识别: {intent}, 置信度: {confidence}, 实体: {entities}")

        # 发送意图识别结果
        yield {
            'type': 'intent',
            'intent': intent,
            'confidence': confidence,
            'entities': entities
        }

        # 2. 根据意图选择处理流程
        if intent == 'order_query':
            async for result in self._handle_order_query(query, entities, chat_history):
                yield result

        elif intent == 'product_query':
            async for result in self._handle_product_query(query, entities, chat_history):
                yield result

        elif intent == 'product_recommend':
            async for result in self._handle_product_recommend(query, entities, chat_history):
                yield result

        elif intent == 'after_sales':
            async for result in self._handle_after_sales(query, entities, chat_history):
                yield result

        elif intent == 'payment':
            async for result in self._handle_payment(query, chat_history):
                yield result

        elif intent == 'greeting':
            async for result in self._handle_greeting():
                yield result

        elif intent == 'farewell':
            async for result in self._handle_farewell():
                yield result

        else:  # consultation 或 general
            async for result in self._handle_consultation(query, entities, chat_history):
                yield result

        # 3. 保存聊天记录
        self._save_chat_message(session_id, user_id, 'user', query, intent, confidence)

    except Exception as e:
        logger.error(f"处理请求失败: {e}")
        yield {
            'type': 'error',
            'message': '抱歉，处理您的请求时出现错误，请稍后再试。'
        }
```

**处理流程**：
1. 意图识别
2. 根据意图路由到对应处理器
3. 流式返回处理结果
4. 保存聊天记录

##### 2.2 订单查询处理
```python
async def _handle_order_query(self, query: str, entities: Dict,
                               chat_history: Optional[List[Dict]] = None) -> AsyncGenerator[Dict, None]:
    """处理订单查询"""
    order_no = entities.get('order_no')
    phone = entities.get('phone')

    if order_no:
        # 根据订单号查询
        order = mysql_client.get_order(order_no)
        if order:
            context = f"订单信息：\n订单号：{order['order_no']}\n状态：{order['order_status']}\n金额：{order['total_amount']}\n下单时间：{order['order_time']}"
            if order['tracking_number']:
                context += f"\n物流单号：{order['tracking_number']}"
        else:
            context = f"未找到订单号为 {order_no} 的订单。"
    elif phone:
        # 根据手机号查询
        context = f"请提供订单号以便查询，或提供更详细的信息。"
    else:
        # 引导用户提供信息
        context = "请提供您的订单号或手机号，我将为您查询订单信息。"

    # 生成回答
    async for chunk in self.generation_engine.generate_stream(query, context, chat_history):
        yield {
            'type': 'response',
            'content': chunk
        }
```

##### 2.3 产品咨询处理
```python
async def _handle_product_query(self, query: str, entities: Dict,
                                 chat_history: Optional[List[Dict]] = None) -> AsyncGenerator[Dict, None]:
    """处理产品咨询"""
    product_name = entities.get('product_name', query)

    # 搜索产品
    products = mysql_client.search_products(product_name, limit=3)

    if products:
        context = "相关产品信息：\n"
        for product in products:
            context += f"\n【{product['name']}】\n"
            context += f"价格：￥{product['price']}\n"
            context += f"描述：{product['description']}\n"
    else:
        context = "未找到相关产品信息。"

    # 生成回答
    async for chunk in self.generation_engine.generate_stream(query, context, chat_history):
        yield {
            'type': 'response',
            'content': chunk
        }
```

##### 2.4 一般咨询处理（RAG）
```python
async def _handle_consultation(self, query: str, entities: Dict,
                               chat_history: Optional[List[Dict]] = None) -> AsyncGenerator[Dict, None]:
    """处理一般咨询（使用RAG）"""
    # RAG检索
    retrieval_results = self.retrieval_engine.retrieve(query)

    if retrieval_results:
        # 格式化上下文
        context = self.retrieval_engine.format_context(retrieval_results)

        # 发送检索到的来源
        yield {
            'type': 'sources',
            'sources': [r.get('metadata', {}).get('title', '') for r in retrieval_results[:3]]
        }
    else:
        context = "知识库中没有找到相关信息，我将尽力回答您的问题。"

    # 生成回答
    async for chunk in self.generation_engine.generate_stream(query, context, chat_history):
        yield {
            'type': 'response',
            'content': chunk
        }
```

---

## 数据流与处理流程

### 完整数据流图

```
用户查询
   │
   ▼
┌─────────────────────────────────────┐
│        Qt前端                       │
│  - 接收用户输入                     │
│  - 发送HTTP请求                     │
│  - 接收流式响应                     │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│      FastAPI Routes                 │
│  POST /api/chat                     │
│  - 解析请求参数                     │
│  - 调用TaskOrchestrator             │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│      TaskOrchestrator               │
│  1. 意图识别 (IntentClassifier)     │
│     - 关键词匹配                     │
│     - 模式匹配                       │
│     - 实体提取                       │
│                                     │
│  2. 路由到对应处理器                │
│     - order_query                   │
│     - product_query                 │
│     - consultation (RAG)            │
│     - ...                           │
└──────────────┬──────────────────────┘
               │
               ▼ (consultation意图)
┌─────────────────────────────────────┐
│      RAG Retrieval Engine           │
│  1. 向量检索 (VectorStore)          │
│     - 文本向量化                     │
│     - ChromaDB查询                  │
│                                     │
│  2. 关键词检索 (MySQL)              │
│     - jieba分词                     │
│     - MySQL全文检索                 │
│                                     │
│  3. 结果合并                        │
│  4. 重排序                          │
│     - 相似度评分                     │
│     - 标题匹配                       │
│     - 内容长度                       │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│      RAG Generation Engine          │
│  1. 构建Prompt                      │
│     - 系统指令                       │
│     - 检索上下文                     │
│     - 对话历史                       │
│     - 用户问题                       │
│                                     │
│  2. 调用DeepSeek API                │
│     - 流式生成                       │
│     - 实时返回                       │
└──────────────┬──────────────────────┘
               │
               ▼
┌─────────────────────────────────────┐
│      流式响应                        │
│  1. 意图识别结果                     │
│     {"type": "intent", ...}         │
│                                     │
│  2. 检索来源                        │
│     {"type": "sources", ...}        │
│                                     │
│  3. 生成内容                        │
│     {"type": "response", "content": "逐字返回"}│
└──────────────┬──────────────────────┘
               │
               ▼
          Qt前端显示
```

### 典型场景示例

#### 场景1：产品咨询（使用RAG）

**用户输入**：
```
你们的退货政策是什么？
```

**处理流程**：

1. **意图识别**：
   - 意图：consultation
   - 置信度：0.85
   - 实体：{}

2. **RAG检索**：
   - 向量检索：找到3篇相关文档
   - 关键词检索：找到2篇相关文档
   - 合并去重：共4篇文档
   - 重排序：按相关性排序

3. **生成回答**：
   - 检索上下文：
     ```
     【退货政策】
     支持七天无理由退货，商品需保持原包装完好...
     
     【售后说明】
     退换货流程：联系客服 -> 申请退货 -> 寄回商品...
     ```
   - DeepSeek生成：
     ```
     您好！关于退货政策，我们支持七天无理由退货...
     ```

4. **流式返回**：
   ```json
   {"type": "intent", "intent": "consultation", "confidence": 0.85}
   {"type": "sources", "sources": ["退货政策", "售后说明"]}
   {"type": "response", "content": "您好"}
   {"type": "response", "content": "！关于"}
   {"type": "response", "content": "退货政策"}
   ...
   ```

#### 场景2：订单查询

**用户输入**：
```
帮我查询订单ORD123456的状态
```

**处理流程**：

1. **意图识别**：
   - 意图：order_query
   - 置信度：0.92
   - 实体：{"order_no": "ORD123456"}

2. **订单查询**：
   - 从MySQL查询订单信息
   - 找到订单：ORD123456
   - 状态：已发货

3. **生成回答**：
   ```
   订单信息：
   订单号：ORD123456
   状态：已发货
   金额：￥299.00
   下单时间：2026-04-10
   物流单号：SF1234567890
   ```

---

## 技术栈与依赖

### Python依赖

#### 核心框架
```txt
fastapi==0.104.1
uvicorn[standard]==0.24.0
pydantic==2.5.0
pydantic-settings==2.1.0
```

#### 数据库
```txt
pymysql==1.1.0
chromadb==0.4.18
```

#### RAG相关
```txt
langchain==0.1.0
langchain-community==0.0.10
openai==1.3.5
```

#### 文档处理
```txt
pypdf==3.17.1
python-docx==1.1.0
beautifulsoup4==4.12.2
jieba==0.42.1
```

#### 工具库
```txt
loguru==0.7.2
python-dotenv==1.0.0
```

### C++/Qt依赖

#### Qt模块
- Qt6.5.3
- QtWidgets
- QtNetwork
- QtSql

#### 项目配置
```qmake
QT += core gui widgets network sql
```

### 外部服务

#### DeepSeek API
- **Base URL**：https://api.deepseek.com/v1
- **Model**：deepseek-chat
- **Features**：
  - Chat completion
  - Streaming support
  - Context window: 16K tokens

#### MySQL数据库
- **Version**：8.0
- **Connection**：本地或远程
- **Tables**：
  - users：用户信息
  - knowledge_base：知识库
  - products：产品信息
  - orders：订单信息
  - chat_history：聊天记录
  - support_tickets：售后工单
  - agent_tool_logs：Agent操作日志
  - system_config：系统配置

---

## 部署与配置

### 环境要求

#### 开发环境
- **操作系统**：Windows 10/11
- **Python**：3.13.5
- **Qt**：6.5.3
- **MySQL**：8.0
- **内存**：≥8GB
- **磁盘**：≥10GB

#### 生产环境
- **操作系统**：Ubuntu 20.04+ / CentOS 7+
- **Python**：3.10+
- **MySQL**：8.0
- **内存**：≥16GB
- **磁盘**：≥50GB

### 配置说明

#### 后端配置 (`server/.env`)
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

#### 数据库初始化
```bash
# 1. 创建数据库
mysql -u root -p < database_init.txt

# 2. 同步知识库到向量库
cd server
python sync_knowledge.py
```

### 启动流程

#### 1. 启动Python后端
```bash
cd server
python main.py
```

**输出示例**：
```
INFO:     Started server process [12345]
INFO:     Waiting for application startup.
INFO:     Application startup complete.
INFO:     Uvicorn running on http://0.0.0.0:8000
INFO:     使用ChromaDB内置embedding模型: all-MiniLM-L6-v2
INFO:     OpenAI客户端初始化成功
INFO:     MySQL连接成功
INFO:     ChromaDB连接成功
```

#### 2. 启动Qt前端
```bash
cd build/Desktop_Qt_6_5_3_MSVC2019_64bit-Debug
./AI_chat.exe
```

#### 3. Docker部署（可选）
```dockerfile
FROM python:3.10-slim

WORKDIR /app

COPY server/requirements.txt .
RUN pip install -r requirements.txt

COPY server/ .

CMD ["python", "main.py"]
```

### API端点

#### 聊天接口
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

#### 其他接口
- `POST /api/knowledge/upload`：上传知识库文档
- `GET /api/knowledge/list`：获取知识库列表
- `DELETE /api/knowledge/{id}`：删除知识库文档
- `GET /api/orders/{order_no}`：查询订单
- `GET /api/products/search`：搜索产品

### 监控与日志

#### 日志配置
```python
from loguru import logger

logger.add("logs/app.log", rotation="500 MB", retention="10 days")
```

#### 日志级别
- **DEBUG**：详细的调试信息
- **INFO**：常规操作信息
- **WARNING**：警告信息
- **ERROR**：错误信息
- **CRITICAL**：严重错误

#### 关键监控指标
- API响应时间
- RAG检索准确率
- 意图分类准确率
- 用户满意度
- 系统资源使用率

---

## 总结

### 技术亮点

1. **RAG系统**：
   - 支持多种文档格式
   - 智能分块策略
   - 混合检索（向量+关键词）
   - 多维度重排序

2. **Agent系统**：
   - 8种意图类型
   - 实体提取
   - 任务编排
   - 流式响应

3. **架构设计**：
   - 前后端分离
   - 微服务架构
   - 异步处理
   - 可扩展性强

4. **用户体验**：
   - 实时流式响应
   - 智能意图识别
   - 上下文保持
   - 友好的UI

### 未来优化方向

1. **RAG优化**：
   - 引入更强大的embedding模型
   - 优化检索算法
   - 支持多轮对话检索
   - 知识图谱集成

2. **Agent增强**：
   - 支持更多意图类型
   - 引入多轮对话管理
   - 增加工具调用能力
   - 支持复杂任务编排

3. **性能优化**：
   - 向量数据库优化
   - 缓存机制
   - 并发处理
   - 负载均衡

4. **功能扩展**：
   - 多模态输入（图片、语音）
   - 多语言支持
   - 个性化推荐
   - 情感分析

---

## 附录

### 常见问题

#### Q1: 如何添加新的知识库文档？
A: 使用sync_knowledge.py脚本同步MySQL数据到ChromaDB：
```bash
cd server
python sync_knowledge.py
```

#### Q2: 如何调整相似度阈值？
A: 修改`server/config.py`中的`similarity_threshold`参数，或直接修改`server/rag/retrieval_engine.py`。

#### Q3: 如何添加新的意图类型？
A: 在`server/agent/intent_classifier.py`中添加新的意图规则，然后在`server/agent/task_orchestrator.py`中添加对应的处理函数。

#### Q4: 如何更换embedding模型？
A: 修改`server/rag/vector_store.py`中的`_init_embedding()`方法，确保使用一致的embedding函数。

### 参考资料

- [ChromaDB文档](https://docs.trychroma.com/)
- [FastAPI文档](https://fastapi.tiangolo.com/)
- [DeepSeek API文档](https://platform.deepseek.com/api-docs/)
- [LangChain文档](https://python.langchain.com/)

---

**文档版本**：v1.0  
**最后更新**：2026年4月15日  
**维护者**：iFlow CLI