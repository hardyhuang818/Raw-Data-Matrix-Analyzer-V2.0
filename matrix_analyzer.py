"""
矩阵数据分析模块
提供矩阵数据的统计分析功能
"""

import numpy as np
from typing import Dict, Tuple, Optional


class MatrixAnalyzer:
    """矩阵数据分析器"""

    def __init__(self, data: np.ndarray):
        """
        初始化分析器

        Args:
            data: 输入数据，可以是2D或3D数组
                 - 2D: (rows, cols)
                 - 3D: (samples, rows, cols)
        """
        self.data = data
        self.shape = data.shape

    def calculate_statistics(self) -> Dict[str, np.ndarray]:
        """
        计算统计信息

        Returns:
            包含avg, max, min, std的字典
        """
        if len(self.shape) == 3:
            # 3D数据：多次采样
            return {
                'avg': np.mean(self.data, axis=0),
                'max': np.max(self.data, axis=0),
                'min': np.min(self.data, axis=0),
                'std': np.std(self.data, axis=0)
            }
        elif len(self.shape) == 2:
            # 2D数据：单次采样
            return {
                'avg': self.data,
                'max': self.data,
                'min': self.data,
                'std': np.zeros_like(self.data)
            }
        else:
            raise ValueError(f"不支持的数据维度: {len(self.shape)}")

    def get_dynamic_range(self) -> Tuple[float, float]:
        """
        获取动态范围

        Returns:
            (最小值, 最大值) 元组
        """
        return float(np.min(self.data)), float(np.max(self.data))

    def get_row_statistics(self, row_idx: int) -> Dict[str, float]:
        """
        获取指定行的统计信息

        Args:
            row_idx: 行索引

        Returns:
            包含该行统计信息的字典
        """
        if len(self.shape) == 3:
            row_data = self.data[:, row_idx, :]
        else:
            row_data = self.data[row_idx, :]

        return {
            'mean': float(np.mean(row_data)),
            'max': float(np.max(row_data)),
            'min': float(np.min(row_data)),
            'std': float(np.std(row_data))
        }

    def get_col_statistics(self, col_idx: int) -> Dict[str, float]:
        """
        获取指定列的统计信息

        Args:
            col_idx: 列索引

        Returns:
            包含该列统计信息的字典
        """
        if len(self.shape) == 3:
            col_data = self.data[:, :, col_idx]
        else:
            col_data = self.data[:, col_idx]

        return {
            'mean': float(np.mean(col_data)),
            'max': float(np.max(col_data)),
            'min': float(np.min(col_data)),
            'std': float(np.std(col_data))
        }

    def find_outliers(
        self,
        threshold: float = 3.0,
        method: str = 'std'
    ) -> np.ndarray:
        """
        查找异常值

        Args:
            threshold: 阈值（标准差倍数）
            method: 方法 ('std' 或 'iqr')

        Returns:
            异常值的布尔掩码
        """
        if method == 'std':
            if len(self.shape) == 3:
                mean = np.mean(self.data, axis=0)
                std = np.std(self.data, axis=0)
                # 检查每个样本
                outliers = np.abs(self.data - mean) > (threshold * std)
                return np.any(outliers, axis=0)
            else:
                mean = np.mean(self.data)
                std = np.std(self.data)
                return np.abs(self.data - mean) > (threshold * std)
        elif method == 'iqr':
            if len(self.shape) == 3:
                data_flat = self.data.reshape(-1, self.data.shape[-1])
            else:
                data_flat = self.data

            q1 = np.percentile(data_flat, 25, axis=0)
            q3 = np.percentile(data_flat, 75, axis=0)
            iqr = q3 - q1

            if len(self.shape) == 3:
                lower_bound = q1 - threshold * iqr
                upper_bound = q3 + threshold * iqr
                outliers = (self.data < lower_bound) | (self.data > upper_bound)
                return np.any(outliers, axis=0)
            else:
                lower_bound = q1 - threshold * iqr
                upper_bound = q3 + threshold * iqr
                return (self.data < lower_bound) | (self.data > upper_bound)
        else:
            raise ValueError(f"不支持的方法: {method}")

    def generate_report(self) -> str:
        """
        生成分析报告

        Returns:
            格式化的报告字符串
        """
        stats = self.calculate_statistics()
        min_val, max_val = self.get_dynamic_range()

        report = []
        report.append("=" * 60)
        report.append("矩阵数据分析报告")
        report.append("=" * 60)
        report.append(f"\n数据形状: {self.shape}")
        report.append(f"动态范围: [{min_val:.2f}, {max_val:.2f}]")
        report.append(f"\n全局统计:")
        report.append(f"  平均值: {np.mean(stats['avg']):.2f}")
        report.append(f"  最大值: {np.max(stats['max']):.2f}")
        report.append(f"  最小值: {np.min(stats['min']):.2f}")
        report.append(f"  标准差: {np.mean(stats['std']):.2f}")
        report.append("=" * 60)

        return "\n".join(report)


def main():
    """主函数 - 演示矩阵分析功能"""
    # 生成示例数据
    np.random.seed(42)
    sample_data = np.random.normal(1500, 50, (10, 16, 36))

    # 创建分析器
    analyzer = MatrixAnalyzer(sample_data)

    # 生成并打印报告
    print(analyzer.generate_report())

    # 获取统计信息
    stats = analyzer.calculate_statistics()
    print(f"\n统计数据形状:")
    print(f"  AVG: {stats['avg'].shape}")
    print(f"  MAX: {stats['max'].shape}")
    print(f"  MIN: {stats['min'].shape}")
    print(f"  STD: {stats['std'].shape}")

    # 查找异常值
    outliers = analyzer.find_outliers(threshold=3.0)
    print(f"\n异常值数量: {np.sum(outliers)}")


if __name__ == "__main__":
    main()
