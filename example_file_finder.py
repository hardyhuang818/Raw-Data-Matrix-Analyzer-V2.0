"""
文件重复查找器使用示例
演示如何使用 FileDuplicateFinder 类
"""

from file_duplicate_finder import FileDuplicateFinder
from colorama import Fore


def example1_basic_usage():
    """示例1: 基本用法 - 扫描当前目录"""
    print(f"{Fore.CYAN}{'='*60}")
    print(f"{Fore.CYAN}示例1: 基本用法 - 扫描当前目录")
    print(f"{Fore.CYAN}{'='*60}\n")

    # 创建查找器实例
    finder = FileDuplicateFinder(hash_algorithm='md5')

    # 扫描当前目录（不递归）
    finder.scan_directory('.', recursive=False)

    # 查找重复文件
    duplicates = finder.find_duplicates()

    # 显示结果
    finder.display_duplicates(duplicates)


def example2_recursive_scan():
    """示例2: 递归扫描子目录"""
    print(f"\n{Fore.CYAN}{'='*60}")
    print(f"{Fore.CYAN}示例2: 递归扫描指定目录及其子目录")
    print(f"{Fore.CYAN}{'='*60}\n")

    finder = FileDuplicateFinder(hash_algorithm='sha256')

    # 递归扫描目录（请根据实际情况修改路径）
    scan_path = r'C:\Users\YourUsername\Documents'  # Windows路径示例
    # 或者使用当前目录
    # scan_path = '.'

    print(f"将要扫描: {scan_path}")
    # finder.scan_directory(scan_path, recursive=True)

    # duplicates = finder.find_duplicates()
    # finder.display_duplicates(duplicates)

    print(f"{Fore.YELLOW}提示: 请修改 scan_path 为实际要扫描的目录路径")


def example3_filter_by_extension():
    """示例3: 按文件扩展名过滤"""
    print(f"\n{Fore.CYAN}{'='*60}")
    print(f"{Fore.CYAN}示例3: 只扫描特定类型的文件")
    print(f"{Fore.CYAN}{'='*60}\n")

    finder = FileDuplicateFinder(hash_algorithm='md5')

    # 只扫描图片文件
    image_extensions = ['.jpg', '.jpeg', '.png', '.gif', '.bmp']

    print(f"只扫描图片文件: {', '.join(image_extensions)}")

    # finder.scan_directory(
    #     r'C:\Users\YourUsername\Pictures',
    #     recursive=True,
    #     file_extensions=image_extensions
    # )

    # duplicates = finder.find_duplicates()
    # finder.display_duplicates(duplicates)

    print(f"{Fore.YELLOW}提示: 请取消注释并修改路径为实际的图片目录")


def example4_filter_by_size():
    """示例4: 按文件大小过滤"""
    print(f"\n{Fore.CYAN}{'='*60}")
    print(f"{Fore.CYAN}示例4: 只扫描特定大小范围的文件")
    print(f"{Fore.CYAN}{'='*60}\n")

    finder = FileDuplicateFinder(hash_algorithm='md5')

    # 只扫描大于1MB且小于100MB的文件
    min_size = 1 * 1024 * 1024  # 1 MB
    max_size = 100 * 1024 * 1024  # 100 MB

    print(f"文件大小范围: {min_size / (1024*1024):.0f} MB - {max_size / (1024*1024):.0f} MB")

    # finder.scan_directory(
    #     r'C:\Users\YourUsername\Downloads',
    #     recursive=True,
    #     min_size=min_size,
    #     max_size=max_size
    # )

    # duplicates = finder.find_duplicates()
    # finder.display_duplicates(duplicates)

    print(f"{Fore.YELLOW}提示: 请取消注释并修改路径为实际目录")


def example5_generate_report():
    """示例5: 生成报告文件"""
    print(f"\n{Fore.CYAN}{'='*60}")
    print(f"{Fore.CYAN}示例5: 扫描并生成报告文件")
    print(f"{Fore.CYAN}{'='*60}\n")

    finder = FileDuplicateFinder(hash_algorithm='md5')

    # 扫描当前目录
    finder.scan_directory('.', recursive=False)

    # 查找重复文件
    duplicates = finder.find_duplicates()

    # 显示结果
    finder.display_duplicates(duplicates)

    # 生成报告
    if duplicates:
        report_file = 'duplicate_files_report.txt'
        finder.generate_report(duplicates, report_file)
        print(f"{Fore.GREEN}报告已保存到: {report_file}")


def example6_multiple_scans():
    """示例6: 多次扫描不同目录"""
    print(f"\n{Fore.CYAN}{'='*60}")
    print(f"{Fore.CYAN}示例6: 对多个目录进行批量扫描")
    print(f"{Fore.CYAN}{'='*60}\n")

    # 要扫描的目录列表
    directories = [
        '.',
        # r'C:\Users\YourUsername\Documents',
        # r'C:\Users\YourUsername\Downloads',
        # r'C:\Users\YourUsername\Pictures',
    ]

    for directory in directories:
        print(f"\n{Fore.YELLOW}{'='*60}")
        print(f"{Fore.YELLOW}扫描目录: {directory}")
        print(f"{Fore.YELLOW}{'='*60}")

        finder = FileDuplicateFinder(hash_algorithm='md5')

        try:
            finder.scan_directory(directory, recursive=True)
            duplicates = finder.find_duplicates()
            finder.display_duplicates(duplicates)

            # 每个目录生成单独的报告
            if duplicates:
                # 清理目录名以用作文件名
                safe_dir_name = directory.replace(':', '').replace('\\', '_').replace('/', '_')
                report_name = f"duplicates_{safe_dir_name}.txt"
                finder.generate_report(duplicates, report_name)

        except Exception as e:
            print(f"{Fore.RED}扫描出错: {e}")


def example7_video_files():
    """示例7: 专门查找重复的视频文件"""
    print(f"\n{Fore.CYAN}{'='*60}")
    print(f"{Fore.CYAN}示例7: 查找重复的视频文件")
    print(f"{Fore.CYAN}{'='*60}\n")

    finder = FileDuplicateFinder(hash_algorithm='sha256')  # 视频文件使用更安全的SHA256

    # 常见视频文件扩展名
    video_extensions = ['.mp4', '.avi', '.mkv', '.mov', '.wmv', '.flv', '.webm']

    print(f"视频格式: {', '.join(video_extensions)}")

    # finder.scan_directory(
    #     r'C:\Users\YourUsername\Videos',
    #     recursive=True,
    #     file_extensions=video_extensions,
    #     min_size=10 * 1024 * 1024  # 至少10MB
    # )

    # duplicates = finder.find_duplicates()
    # finder.display_duplicates(duplicates)

    # if duplicates:
    #     finder.generate_report(duplicates, 'duplicate_videos_report.txt')

    print(f"{Fore.YELLOW}提示: 请取消注释并修改路径为实际的视频目录")


def example8_documents():
    """示例8: 查找重复的文档文件"""
    print(f"\n{Fore.CYAN}{'='*60}")
    print(f"{Fore.CYAN}示例8: 查找重复的文档文件")
    print(f"{Fore.CYAN}{'='*60}\n")

    finder = FileDuplicateFinder(hash_algorithm='md5')

    # 常见文档文件扩展名
    doc_extensions = [
        '.doc', '.docx',  # Word
        '.xls', '.xlsx',  # Excel
        '.ppt', '.pptx',  # PowerPoint
        '.pdf',           # PDF
        '.txt',           # 文本文件
    ]

    print(f"文档格式: {', '.join(doc_extensions)}")

    # finder.scan_directory(
    #     r'C:\Users\YourUsername\Documents',
    #     recursive=True,
    #     file_extensions=doc_extensions
    # )

    # duplicates = finder.find_duplicates()
    # finder.display_duplicates(duplicates)

    # if duplicates:
    #     finder.generate_report(duplicates, 'duplicate_documents_report.txt')

    print(f"{Fore.YELLOW}提示: 请取消注释并修改路径为实际的文档目录")


def main():
    """运行所有示例"""
    print(f"{Fore.MAGENTA}{'='*60}")
    print(f"{Fore.MAGENTA}文件重复查找器 - 使用示例集")
    print(f"{Fore.MAGENTA}{'='*60}\n")

    # 运行示例1: 基本用法
    example1_basic_usage()

    # 其他示例需要修改路径后才能运行
    example2_recursive_scan()
    example3_filter_by_extension()
    example4_filter_by_size()

    # 运行示例5: 生成报告
    # example5_generate_report()

    # 运行示例6: 多次扫描
    # example6_multiple_scans()

    # 运行示例7: 视频文件
    example7_video_files()

    # 运行示例8: 文档文件
    example8_documents()

    print(f"\n{Fore.GREEN}{'='*60}")
    print(f"{Fore.GREEN}示例演示完成!")
    print(f"{Fore.GREEN}{'='*60}")
    print(f"\n{Fore.CYAN}提示: 请根据实际需求修改路径和参数后运行相应的示例")


if __name__ == "__main__":
    main()
