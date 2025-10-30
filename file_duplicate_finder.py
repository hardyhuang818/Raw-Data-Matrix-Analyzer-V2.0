"""
文件重复查找器模块
用于在Windows 11系统中搜索并找出重复的文件
"""

import os
import hashlib
from pathlib import Path
from collections import defaultdict
from typing import Dict, List, Tuple, Optional
from colorama import Fore, Style, init

# 初始化colorama以支持Windows终端颜色
init(autoreset=True)


class FileDuplicateFinder:
    """文件重复查找器类"""

    def __init__(self, hash_algorithm: str = 'md5'):
        """
        初始化文件重复查找器

        参数:
            hash_algorithm: 哈希算法，可选 'md5', 'sha1', 'sha256'
        """
        self.hash_algorithm = hash_algorithm
        self.file_hashes: Dict[str, List[str]] = defaultdict(list)
        self.file_sizes: Dict[int, List[str]] = defaultdict(list)
        self.scanned_files = 0
        self.total_size = 0

    def calculate_file_hash(self, file_path: str, block_size: int = 65536) -> Optional[str]:
        """
        计算文件的哈希值

        参数:
            file_path: 文件路径
            block_size: 读取块大小，默认64KB

        返回:
            文件的哈希值字符串，如果出错返回None
        """
        try:
            if self.hash_algorithm == 'md5':
                hasher = hashlib.md5()
            elif self.hash_algorithm == 'sha1':
                hasher = hashlib.sha1()
            elif self.hash_algorithm == 'sha256':
                hasher = hashlib.sha256()
            else:
                raise ValueError(f"不支持的哈希算法: {self.hash_algorithm}")

            with open(file_path, 'rb') as f:
                while True:
                    data = f.read(block_size)
                    if not data:
                        break
                    hasher.update(data)

            return hasher.hexdigest()
        except (IOError, OSError) as e:
            print(f"{Fore.RED}读取文件失败: {file_path}, 错误: {e}")
            return None

    def scan_directory(self, directory: str, recursive: bool = True,
                      file_extensions: Optional[List[str]] = None,
                      min_size: int = 0,
                      max_size: Optional[int] = None) -> None:
        """
        扫描目录中的文件

        参数:
            directory: 要扫描的目录路径
            recursive: 是否递归扫描子目录
            file_extensions: 要扫描的文件扩展名列表，如 ['.txt', '.jpg']，None表示所有文件
            min_size: 最小文件大小（字节），默认0
            max_size: 最大文件大小（字节），None表示无限制
        """
        print(f"{Fore.CYAN}开始扫描目录: {directory}")
        print(f"{Fore.CYAN}递归扫描: {'是' if recursive else '否'}")

        if file_extensions:
            print(f"{Fore.CYAN}文件扩展名过滤: {', '.join(file_extensions)}")

        path = Path(directory)

        if not path.exists():
            print(f"{Fore.RED}错误: 目录不存在: {directory}")
            return

        if not path.is_dir():
            print(f"{Fore.RED}错误: 路径不是目录: {directory}")
            return

        # 遍历目录
        if recursive:
            file_list = path.rglob('*')
        else:
            file_list = path.glob('*')

        for file_path in file_list:
            if file_path.is_file():
                # 检查文件扩展名
                if file_extensions and file_path.suffix.lower() not in file_extensions:
                    continue

                try:
                    file_size = file_path.stat().st_size

                    # 检查文件大小
                    if file_size < min_size:
                        continue
                    if max_size is not None and file_size > max_size:
                        continue

                    # 先按文件大小分组（相同大小的文件才可能重复）
                    self.file_sizes[file_size].append(str(file_path))
                    self.scanned_files += 1
                    self.total_size += file_size

                    # 每100个文件显示一次进度
                    if self.scanned_files % 100 == 0:
                        print(f"{Fore.YELLOW}已扫描 {self.scanned_files} 个文件...", end='\r')

                except (IOError, OSError) as e:
                    print(f"{Fore.RED}无法访问文件: {file_path}, 错误: {e}")

        print(f"\n{Fore.GREEN}扫描完成! 共扫描 {self.scanned_files} 个文件")
        print(f"{Fore.GREEN}总大小: {self._format_size(self.total_size)}")

    def find_duplicates(self) -> Dict[str, List[str]]:
        """
        查找重复文件

        返回:
            字典，键为文件哈希值，值为具有相同哈希值的文件路径列表
        """
        print(f"\n{Fore.CYAN}正在检测重复文件...")

        # 只对相同大小的文件计算哈希
        potential_duplicates = {size: files for size, files in self.file_sizes.items()
                               if len(files) > 1}

        if not potential_duplicates:
            print(f"{Fore.GREEN}没有找到可能重复的文件（基于文件大小）")
            return {}

        print(f"{Fore.YELLOW}发现 {sum(len(files) for files in potential_duplicates.values())} 个可能重复的文件")
        print(f"{Fore.CYAN}正在计算文件哈希值...")

        processed = 0
        total_to_process = sum(len(files) for files in potential_duplicates.values())

        for size, files in potential_duplicates.items():
            for file_path in files:
                file_hash = self.calculate_file_hash(file_path)
                if file_hash:
                    self.file_hashes[file_hash].append(file_path)

                processed += 1
                if processed % 10 == 0:
                    progress = (processed / total_to_process) * 100
                    print(f"{Fore.YELLOW}计算进度: {progress:.1f}% ({processed}/{total_to_process})", end='\r')

        print(f"\n{Fore.GREEN}哈希计算完成!")

        # 只返回真正重复的文件（有多个文件具有相同哈希值）
        duplicates = {hash_val: files for hash_val, files in self.file_hashes.items()
                     if len(files) > 1}

        return duplicates

    def display_duplicates(self, duplicates: Dict[str, List[str]]) -> None:
        """
        显示重复文件列表

        参数:
            duplicates: 重复文件字典
        """
        if not duplicates:
            print(f"\n{Fore.GREEN}{'='*60}")
            print(f"{Fore.GREEN}没有找到重复的文件!")
            print(f"{Fore.GREEN}{'='*60}")
            return

        total_duplicate_files = sum(len(files) for files in duplicates.values())
        total_duplicate_groups = len(duplicates)

        print(f"\n{Fore.RED}{'='*60}")
        print(f"{Fore.RED}发现 {total_duplicate_groups} 组重复文件，共 {total_duplicate_files} 个文件")
        print(f"{Fore.RED}{'='*60}\n")

        wasted_space = 0

        for idx, (hash_val, files) in enumerate(duplicates.items(), 1):
            file_size = Path(files[0]).stat().st_size
            group_wasted = file_size * (len(files) - 1)
            wasted_space += group_wasted

            print(f"{Fore.YELLOW}重复组 #{idx}:")
            print(f"{Fore.CYAN}  哈希值: {hash_val}")
            print(f"{Fore.CYAN}  文件大小: {self._format_size(file_size)}")
            print(f"{Fore.CYAN}  重复数量: {len(files)} 个文件")
            print(f"{Fore.MAGENTA}  浪费空间: {self._format_size(group_wasted)}")
            print(f"{Fore.WHITE}  文件列表:")

            for file_path in files:
                print(f"    - {file_path}")

            print()

        print(f"{Fore.RED}{'='*60}")
        print(f"{Fore.RED}总计浪费的存储空间: {self._format_size(wasted_space)}")
        print(f"{Fore.RED}{'='*60}\n")

    def generate_report(self, duplicates: Dict[str, List[str]], output_file: str) -> None:
        """
        生成重复文件报告到文本文件

        参数:
            duplicates: 重复文件字典
            output_file: 输出文件路径
        """
        try:
            with open(output_file, 'w', encoding='utf-8') as f:
                f.write("=" * 60 + "\n")
                f.write("文件重复检测报告\n")
                f.write("=" * 60 + "\n\n")

                if not duplicates:
                    f.write("没有找到重复的文件!\n")
                    return

                total_duplicate_files = sum(len(files) for files in duplicates.values())
                total_duplicate_groups = len(duplicates)

                f.write(f"扫描的文件总数: {self.scanned_files}\n")
                f.write(f"重复文件组数: {total_duplicate_groups}\n")
                f.write(f"重复文件总数: {total_duplicate_files}\n\n")

                wasted_space = 0

                for idx, (hash_val, files) in enumerate(duplicates.items(), 1):
                    file_size = Path(files[0]).stat().st_size
                    group_wasted = file_size * (len(files) - 1)
                    wasted_space += group_wasted

                    f.write(f"重复组 #{idx}:\n")
                    f.write(f"  哈希值: {hash_val}\n")
                    f.write(f"  文件大小: {self._format_size(file_size)}\n")
                    f.write(f"  重复数量: {len(files)} 个文件\n")
                    f.write(f"  浪费空间: {self._format_size(group_wasted)}\n")
                    f.write(f"  文件列表:\n")

                    for file_path in files:
                        f.write(f"    - {file_path}\n")

                    f.write("\n")

                f.write("=" * 60 + "\n")
                f.write(f"总计浪费的存储空间: {self._format_size(wasted_space)}\n")
                f.write("=" * 60 + "\n")

            print(f"{Fore.GREEN}报告已生成: {output_file}")

        except (IOError, OSError) as e:
            print(f"{Fore.RED}生成报告失败: {e}")

    @staticmethod
    def _format_size(size: int) -> str:
        """
        格式化文件大小

        参数:
            size: 文件大小（字节）

        返回:
            格式化后的字符串
        """
        for unit in ['B', 'KB', 'MB', 'GB', 'TB']:
            if size < 1024.0:
                return f"{size:.2f} {unit}"
            size /= 1024.0
        return f"{size:.2f} PB"

    def reset(self) -> None:
        """重置扫描结果"""
        self.file_hashes.clear()
        self.file_sizes.clear()
        self.scanned_files = 0
        self.total_size = 0


def main():
    """主函数示例"""
    print(f"{Fore.CYAN}{'='*60}")
    print(f"{Fore.CYAN}文件重复查找器 - Windows 11")
    print(f"{Fore.CYAN}{'='*60}\n")

    # 创建查找器实例
    finder = FileDuplicateFinder(hash_algorithm='md5')

    # 获取用户输入
    directory = input("请输入要扫描的目录路径: ").strip()

    if not directory:
        print(f"{Fore.RED}错误: 未输入目录路径")
        return

    # 询问是否递归扫描
    recursive_input = input("是否递归扫描子目录? (y/n, 默认y): ").strip().lower()
    recursive = recursive_input != 'n'

    # 询问文件扩展名过滤
    extensions_input = input("输入文件扩展名过滤（逗号分隔，如 .jpg,.png，留空表示所有文件）: ").strip()
    extensions = None
    if extensions_input:
        extensions = [ext.strip() if ext.startswith('.') else '.' + ext.strip()
                     for ext in extensions_input.split(',')]

    # 扫描目录
    finder.scan_directory(directory, recursive=recursive, file_extensions=extensions)

    # 查找重复文件
    duplicates = finder.find_duplicates()

    # 显示结果
    finder.display_duplicates(duplicates)

    # 询问是否生成报告
    if duplicates:
        save_report = input("\n是否生成报告文件? (y/n): ").strip().lower()
        if save_report == 'y':
            report_path = input("输入报告文件路径 (默认: duplicate_report.txt): ").strip()
            if not report_path:
                report_path = "duplicate_report.txt"
            finder.generate_report(duplicates, report_path)


if __name__ == "__main__":
    main()
