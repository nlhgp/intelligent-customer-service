"""
自动整理项目文件
将临时和调试脚本移动到scripts目录
"""
import os
import shutil
from pathlib import Path

def organize_files():
    """整理项目文件"""

    # 获取当前目录
    current_dir = Path(__file__).parent
    scripts_dir = current_dir / "scripts"

    # 确保scripts目录存在
    scripts_dir.mkdir(exist_ok=True)

    # 需要移动的文件列表
    files_to_move = [
        "sync_knowledge.py",
        "reset_chroma.py",
        "force_reset.py",
        "test_api.py",
        "debug_retrieval.py",
        "debug_detailed.py",
        "check_similarity.py"
    ]

    print("=" * 60)
    print("开始整理项目文件")
    print("=" * 60)

    moved_count = 0
    skipped_count = 0

    for filename in files_to_move:
        source = current_dir / filename
        target = scripts_dir / filename

        if source.exists():
            # 如果目标文件已存在，先备份
            if target.exists():
                backup_file = scripts_dir / f"{filename}.bak"
                shutil.copy2(target, backup_file)
                print(f"⚠️  已备份: {filename} -> {filename}.bak")

            # 移动文件
            shutil.move(str(source), str(target))
            print(f"✓ 已移动: {filename} -> scripts/")
            moved_count += 1
        else:
            print(f"⊘ 跳过: {filename} (文件不存在)")
            skipped_count += 1

    print("=" * 60)
    print(f"整理完成！")
    print(f"  移动文件: {moved_count}")
    print(f"  跳过文件: {skipped_count}")
    print("=" * 60)

    # 显示整理后的目录结构
    print("\n整理后的目录结构:")
    print(f"server/")
    print(f"├── main.py")
    print(f"├── config.py")
    print(f"├── .env")
    print(f"├── requirements.txt")
    print(f"├── scripts/")
    for filename in files_to_move:
        print(f"│   ├── {filename}")
    print(f"├── agent/")
    print(f"├── api/")
    print(f"├── database/")
    print(f"├── models/")
    print(f"├── rag/")
    print(f"├── services/")
    print(f"├── data/")
    print(f"├── logs/")
    print(f"└── uploads/")

    print("\n使用方法:")
    print(f"  启动服务: python main.py")
    print(f"  使用工具: python scripts/sync_knowledge.py")

if __name__ == "__main__":
    organize_files()