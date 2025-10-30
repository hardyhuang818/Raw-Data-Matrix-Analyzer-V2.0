"""
动态范围测试显示模块
用于显示矩阵数据的统计信息（AVG、MAX、MIN、STD）
"""

import numpy as np
from typing import Optional, Union
from colorama import init, Fore, Back, Style

# 初始化colorama
init(autoreset=True)


class DynamicRangeDisplay:
    """动态范围测试显示类"""

    def __init__(self, rows: int = 16, cols: int = 36):
        """
        初始化显示对象

        Args:
            rows: 矩阵行数，默认16
            cols: 矩阵列数，默认36
        """
        self.rows = rows
        self.cols = cols

    def _print_section_header(self, title: str, bg_color: str):
        """
        打印区域标题（带背景色）

        Args:
            title: 标题文本
            bg_color: 背景颜色代码
        """
        print(f"\n{bg_color}{Style.BRIGHT}{title}{Style.RESET_ALL}")

    def _print_table_header(self, bg_color: str):
        """
        打印表格表头

        Args:
            bg_color: 背景颜色代码
        """
        header_parts = [f"{bg_color}{'Row':>4}{Style.RESET_ALL}"]
        for col in range(self.cols):
            header_parts.append(f"{bg_color}{f'Col{col}':>6}{Style.RESET_ALL}")
        print(" | ".join(header_parts))

    def _print_data_row(self, row_idx: int, row_data: np.ndarray):
        """
        打印数据行

        Args:
            row_idx: 行索引
            row_data: 行数据
        """
        row_parts = [f"{row_idx:>4}"]
        for val in row_data:
            row_parts.append(f"{val:>6.0f}" if not np.isnan(val) else f"{'N/A':>6}")
        print(" | ".join(row_parts))

    def _print_matrix_table(self, title: str, data: np.ndarray, bg_color: str):
        """
        打印完整的矩阵表格

        Args:
            title: 表格标题
            data: 矩阵数据
            bg_color: 背景颜色代码
        """
        # 打印标题
        self._print_section_header(title, bg_color)

        # 打印表头
        self._print_table_header(bg_color)

        # 打印数据行
        for row_idx in range(min(self.rows, data.shape[0])):
            self._print_data_row(row_idx, data[row_idx])

        # 打印空行（区域间隔）
        print()
        print()

    def show_dynamic_range_test(
        self,
        bin_number: int,
        data: Optional[np.ndarray] = None,
        avg_data: Optional[np.ndarray] = None,
        max_data: Optional[np.ndarray] = None,
        min_data: Optional[np.ndarray] = None,
        std_data: Optional[np.ndarray] = None
    ):
        """
        显示动态范围测试结果

        Args:
            bin_number: Bin编号
            data: 原始数据（如果提供，将自动计算统计值）
            avg_data: 平均值数据
            max_data: 最大值数据
            min_data: 最小值数据
            std_data: 标准差数据
        """
        # 打印Bin标题
        print(f"\nBin #{bin_number}: Dynamic Range Test\n")

        # 如果提供了原始数据，计算统计值
        if data is not None:
            # 假设data是3D数组: (samples, rows, cols)
            if len(data.shape) == 3:
                avg_data = np.mean(data, axis=0)
                max_data = np.max(data, axis=0)
                min_data = np.min(data, axis=0)
                std_data = np.std(data, axis=0)
            # 如果是2D数组，直接使用
            elif len(data.shape) == 2:
                avg_data = data

        # 显示平均值 (AVG) - 蓝色背景
        if avg_data is not None:
            self._print_matrix_table(
                "===== 平均值 (AVG) =====",
                avg_data,
                Back.BLUE + Fore.WHITE
            )

        # 显示最大值 (MAX) - 红色背景
        if max_data is not None:
            self._print_matrix_table(
                "===== 最大值 (MAX) =====",
                max_data,
                Back.RED + Fore.WHITE
            )

        # 显示最小值 (MIN) - 绿色背景
        if min_data is not None:
            self._print_matrix_table(
                "===== 最小值 (MIN) =====",
                min_data,
                Back.GREEN + Fore.BLACK
            )

        # 显示标准差 (STD) - 橙色背景（使用黄色+红色模拟）
        if std_data is not None:
            self._print_matrix_table(
                "===== 标准差 (STD) =====",
                std_data,
                Back.YELLOW + Fore.BLACK
            )

    def generate_sample_data(self, base_value: float = 1500, variation: float = 50):
        """
        生成示例数据用于测试

        Args:
            base_value: 基准值
            variation: 变化范围

        Returns:
            包含AVG、MAX、MIN、STD的字典
        """
        np.random.seed(42)

        # 生成模拟的多次采样数据
        num_samples = 10
        samples = np.random.normal(
            base_value,
            variation,
            (num_samples, self.rows, self.cols)
        )

        return {
            'avg': np.mean(samples, axis=0),
            'max': np.max(samples, axis=0),
            'min': np.min(samples, axis=0),
            'std': np.std(samples, axis=0)
        }


def main():
    """主函数 - 演示动态范围测试显示"""
    # 创建显示对象
    display = DynamicRangeDisplay(rows=16, cols=36)

    # 生成示例数据
    print("正在生成示例数据...")
    sample_data = display.generate_sample_data(base_value=1520, variation=30)

    # 显示动态范围测试结果
    display.show_dynamic_range_test(
        bin_number=7,
        avg_data=sample_data['avg'],
        max_data=sample_data['max'],
        min_data=sample_data['min'],
        std_data=sample_data['std']
    )

    print("\n动态范围测试显示完成！")


if __name__ == "__main__":
    main()
