"""folder_report 的单元测试。"""

from pathlib import Path

import pytest

from app.folder_report import format_report, human_size, scan_folder


@pytest.mark.parametrize(
    ("num_bytes", "expected"),
    [
        (0, "0 B"),
        (1023, "1023 B"),
        (1024, "1.0 KB"),
        (1536, "1.5 KB"),
        (1024 * 1024, "1.0 MB"),
        (1024**3, "1.0 GB"),
    ],
)
def test_human_size(num_bytes: int, expected: str) -> None:
    assert human_size(num_bytes) == expected


def test_human_size_rejects_negative() -> None:
    with pytest.raises(ValueError):
        human_size(-1)


def test_scan_folder(tmp_path: Path) -> None:
    (tmp_path / "a.txt").write_text("hello", encoding="utf-8")  # 5 bytes
    sub = tmp_path / "sub"
    sub.mkdir()
    (sub / "b.txt").write_text("world!", encoding="utf-8")  # 6 bytes

    stats = scan_folder(tmp_path)

    assert stats == {"files": 2, "dirs": 1, "bytes": 11}


def test_scan_folder_missing(tmp_path: Path) -> None:
    with pytest.raises(FileNotFoundError):
        scan_folder(tmp_path / "not-exist")


def test_scan_folder_not_a_directory(tmp_path: Path) -> None:
    file_path = tmp_path / "file.txt"
    file_path.write_text("x", encoding="utf-8")
    with pytest.raises(NotADirectoryError):
        scan_folder(file_path)


def test_format_report() -> None:
    stats = {"files": 3, "dirs": 1, "bytes": 1536}
    assert format_report(stats) == "文件: 3 个 | 子目录: 1 个 | 总大小: 1.5 KB"

def test_scan_folder_empty_dir(tmp_path: Path) -> None:
    assert scan_folder(tmp_path) == {"files": 0, "dirs": 0, "bytes": 0}