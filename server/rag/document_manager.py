"""
文档管理器
负责文档上传、解析、分块和预处理
"""
import os
import re
from typing import List, Dict, Tuple, Optional
from pathlib import Path
from loguru import logger

try:
    from pypdf import PdfReader
    from docx import Document as DocxDocument
    from bs4 import BeautifulSoup
except ImportError:
    logger.warning("部分文档处理库未安装，请安装：pip install pypdf python-docx beautifulsoup4")


class DocumentManager:
    """文档管理器"""

    def __init__(self):
        """初始化文档管理器"""
        self.supported_formats = ['.txt', '.pdf', '.docx', '.html', '.md']

    def parse_document(self, file_path: str) -> Optional[str]:
        """
        解析文档内容

        Args:
            file_path: 文件路径

        Returns:
            文档文本内容
        """
        try:
            file_ext = Path(file_path).suffix.lower()

            if file_ext == '.txt':
                return self._parse_txt(file_path)
            elif file_ext == '.pdf':
                return self._parse_pdf(file_path)
            elif file_ext == '.docx':
                return self._parse_docx(file_path)
            elif file_ext in ['.html', '.htm']:
                return self._parse_html(file_path)
            elif file_ext == '.md':
                return self._parse_txt(file_path)
            else:
                logger.error(f"不支持的文件格式: {file_ext}")
                return None

        except Exception as e:
            logger.error(f"文档解析失败: {e}")
            return None

    def _parse_txt(self, file_path: str) -> str:
        """解析TXT文件"""
        with open(file_path, 'r', encoding='utf-8') as f:
            return f.read()

    def _parse_pdf(self, file_path: str) -> str:
        """解析PDF文件"""
        try:
            reader = PdfReader(file_path)
            text = ""
            for page in reader.pages:
                text += page.extract_text() + "\n"
            return text
        except Exception as e:
            logger.error(f"PDF解析失败: {e}")
            return ""

    def _parse_docx(self, file_path: str) -> str:
        """解析DOCX文件"""
        try:
            doc = DocxDocument(file_path)
            text = ""
            for paragraph in doc.paragraphs:
                text += paragraph.text + "\n"
            return text
        except Exception as e:
            logger.error(f"DOCX解析失败: {e}")
            return ""

    def _parse_html(self, file_path: str) -> str:
        """解析HTML文件"""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                html = f.read()
            soup = BeautifulSoup(html, 'html.parser')
            return soup.get_text(separator='\n', strip=True)
        except Exception as e:
            logger.error(f"HTML解析失败: {e}")
            return ""

    def clean_text(self, text: str) -> str:
        """
        清洗文本

        Args:
            text: 原始文本

        Returns:
            清洗后的文本
        """
        # 移除多余空白字符
        text = re.sub(r'\s+', ' ', text)

        # 移除特殊字符（保留中文、英文、数字、标点）
        text = re.sub(r'[^\u4e00-\u9fa5a-zA-Z0-9\s，。！？、；：""''（）《》【】]', '', text)

        # 移除连续空行
        text = re.sub(r'\n\s*\n', '\n\n', text)

        return text.strip()

    def chunk_document(self, text: str, chunk_size: int = 800, overlap: int = 150,
                      strategy: str = 'semantic') -> List[str]:
        """
        文档分块

        Args:
            text: 文档文本
            chunk_size: 分块大小
            overlap: 块间重叠大小
            strategy: 分块策略 (semantic/fixed)

        Returns:
            分块列表
        """
        if strategy == 'semantic':
            return self._semantic_chunk(text, chunk_size, overlap)
        else:
            return self._fixed_chunk(text, chunk_size, overlap)

    def _fixed_chunk(self, text: str, chunk_size: int, overlap: int) -> List[str]:
        """固定长度分块"""
        chunks = []
        start = 0

        while start < len(text):
            end = start + chunk_size

            # 尝试在句号处分割
            if end < len(text):
                last_period = text.rfind('。', start, end)
                if last_period > start + chunk_size // 2:
                    end = last_period + 1

            chunk = text[start:end].strip()
            if chunk:
                chunks.append(chunk)

            start = end - overlap

        return chunks

    def _semantic_chunk(self, text: str, chunk_size: int, overlap: int) -> List[str]:
        """语义分块（按段落）"""
        # 按段落分割
        paragraphs = [p.strip() for p in text.split('\n') if p.strip()]

        chunks = []
        current_chunk = ""
        current_length = 0

        for paragraph in paragraphs:
            # 如果单个段落过长，需要进一步分割
            if len(paragraph) > chunk_size:
                if current_chunk:
                    chunks.append(current_chunk.strip())
                    current_chunk = ""
                    current_length = 0

                sub_chunks = self._fixed_chunk(paragraph, chunk_size, overlap)
                chunks.extend(sub_chunks[:-1])
                current_chunk = sub_chunks[-1]
                current_length = len(current_chunk)
            else:
                # 累积段落
                if current_length + len(paragraph) + 1 <= chunk_size:
                    current_chunk += paragraph + "\n"
                    current_length += len(paragraph) + 1
                else:
                    if current_chunk:
                        chunks.append(current_chunk.strip())
                    current_chunk = paragraph + "\n"
                    current_length = len(paragraph) + 1

        if current_chunk:
            chunks.append(current_chunk.strip())

        return chunks

    def extract_metadata(self, file_path: str, category: str, industry: str,
                        title: Optional[str] = None) -> Dict:
        """
        提取文档元数据

        Args:
            file_path: 文件路径
            category: 分类
            industry: 行业
            title: 标题（可选）

        Returns:
            元数据字典
        """
        file_name = Path(file_path).stem

        return {
            "file_name": file_name,
            "file_path": file_path,
            "category": category,
            "industry": industry,
            "title": title or file_name,
            "chunk_count": 0,  # 将在分块后更新
            "created_at": None  # 将在数据库中更新
        }

    def process_document(self, file_path: str, category: str, industry: str,
                        chunk_size: int = 800, overlap: int = 150) -> Tuple[List[str], Dict]:
        """
        处理文档：解析 -> 清洗 -> 分块 -> 提取元数据

        Args:
            file_path: 文件路径
            category: 分类
            industry: 行业
            chunk_size: 分块大小
            overlap: 重叠大小

        Returns:
            (分块列表, 元数据)
        """
        # 解析文档
        text = self.parse_document(file_path)
        if not text:
            return [], {}

        # 清洗文本
        text = self.clean_text(text)

        # 分块
        chunks = self.chunk_document(text, chunk_size, overlap)

        # 提取元数据
        metadata = self.extract_metadata(file_path, category, industry)
        metadata['chunk_count'] = len(chunks)

        logger.info(f"文档处理完成: {file_path}, 分块数: {len(chunks)}")

        return chunks, metadata


# 全局文档管理器实例
document_manager = DocumentManager()