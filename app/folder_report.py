"""文件夹体检报告：统计目录大小与文件数量。"""

from __future__ import annotations

import os
from pathlib import Path
from typing import Dict


def human_size(num_bytes: int) -> str:
    """把字节数转成易读的字符串，例如 1536 -> '1.5 KB'。"""
    if num_bytes < 0:
        raise ValueError("num_bytes must be non-negative")

    units = ["B", "KB", "MB", "GB", "TB"]
    size = float(num_bytes)
    for unit in units:
        if size < 1024 or unit == units[-1]:
            if unit == "B":
                return f"{int(size)} B"
            return f"{size:.1f} {unit}"
        size /= 1024
    return f"{size:.1f} TB"


def scan_folder(root: Path) -> Dict[str, int]:
    """统计目录下的文件数、子目录数和总字节数。"""
    root = Path(root)
    if not root.exists():
        raise FileNotFoundError(f"folder not found: {root}")
    if not root.is_dir():
        raise NotADirectoryError(f"not a directory: {root}")

    file_count = 0
    dir_count = 0
    total_bytes = 0
    for current, dirs, files in os.walk(root):
        dir_count += len(dirs)
        for name in files:
            file_count += 1
            total_bytes += (Path(current) / name).stat().st_size

    return {"files": file_count, "dirs": dir_count, "bytes": total_bytes}


def format_report(stats: Dict[str, int]) -> str:
    """把统计结果格式化成一行报告。"""
    return (
        f"文件: {stats['files']} 个 | "
        f"子目录: {stats['dirs']} 个 | "
        f"总大小: {human_size(stats['bytes'])}"
    )


if __name__ == "__main__":
    import sys

    target = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(".")
    print(format_report(scan_folder(target)))
