"""文件夹体检报告：统计目录大小与文件数量。"""

from __future__ import annotations

import os
from pathlib import Path
from typing import Dict


def human_size(num_bytes: int) -> str:
    """把字节数转成易读的字符串，例如 1536 -> '1.5 KB'。"""
    # 负数没有大小意义，直接报错
    if num_bytes < 0:
        raise ValueError("num_bytes must be non-negative")

    # 从小到大排列的单位，循环中每除一次 1024 就升一级
    units = ["B", "KB", "MB", "GB", "TB"]
    size = float(num_bytes)  # 转成 float 以便做小数除法
    for unit in units:
        # 小于 1024 说明已经找到合适的单位；最后一级 TB 兜底，防止循环结束后没有返回
        if size < 1024 or unit == units[-1]:
            # 字节不需要小数，保持整数显示
            if unit == "B":
                return f"{int(size)} B"
            # 其余单位保留一位小数
            return f"{size:.1f} {unit}"
        # 再升一级单位
        size /= 1024
    # 理论上不会走到这里（循环内已兜底返回），作为静态检查的保底语句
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
