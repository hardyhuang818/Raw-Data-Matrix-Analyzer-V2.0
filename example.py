"""
示例程序 - 演示如何使用Raw Data Matrix Analyzer
"""

import numpy as np
from dynamic_range_display import DynamicRangeDisplay
from matrix_analyzer import MatrixAnalyzer


def example_1_simple_display():
    """示例1: 简单的动态范围测试显示"""
    print("\n" + "=" * 80)
    print("示例 1: 简单的动态范围测试显示")
    print("=" * 80)

    # 创建显示对象
    display = DynamicRangeDisplay(rows=16, cols=36)

    # 生成示例数据
    sample_data = display.generate_sample_data(base_value=1520, variation=30)

    # 显示结果
    display.show_dynamic_range_test(
        bin_number=7,
        avg_data=sample_data['avg'],
        max_data=sample_data['max'],
        min_data=sample_data['min'],
        std_data=sample_data['std']
    )


def example_2_with_analyzer():
    """示例2: 结合矩阵分析器使用"""
    print("\n" + "=" * 80)
    print("示例 2: 使用矩阵分析器")
    print("=" * 80)

    # 生成3D数据 (10个样本, 16行, 36列)
    np.random.seed(123)
    raw_data = np.random.normal(1500, 40, (10, 16, 36))

    # 创建分析器
    analyzer = MatrixAnalyzer(raw_data)

    # 打印分析报告
    print(analyzer.generate_report())

    # 获取统计数据
    stats = analyzer.calculate_statistics()

    # 创建显示对象并显示结果
    display = DynamicRangeDisplay(rows=16, cols=36)
    display.show_dynamic_range_test(
        bin_number=5,
        avg_data=stats['avg'],
        max_data=stats['max'],
        min_data=stats['min'],
        std_data=stats['std']
    )


def example_3_custom_data():
    """示例3: 使用自定义数据"""
    print("\n" + "=" * 80)
    print("示例 3: 自定义数据显示")
    print("=" * 80)

    # 创建自定义数据
    rows, cols = 16, 36

    # 创建渐变数据
    avg_data = np.zeros((rows, cols))
    for i in range(rows):
        for j in range(cols):
            avg_data[i, j] = 1500 + i * 2 + j * 0.5

    # 基于平均值创建max和min
    max_data = avg_data + 50
    min_data = avg_data - 50
    std_data = np.full((rows, cols), 15.0)

    # 显示结果
    display = DynamicRangeDisplay(rows=rows, cols=cols)
    display.show_dynamic_range_test(
        bin_number=3,
        avg_data=avg_data,
        max_data=max_data,
        min_data=min_data,
        std_data=std_data
    )


def example_4_outlier_detection():
    """示例4: 异常值检测"""
    print("\n" + "=" * 80)
    print("示例 4: 异常值检测")
    print("=" * 80)

    # 生成数据并添加一些异常值
    np.random.seed(456)
    raw_data = np.random.normal(1500, 30, (10, 16, 36))

    # 添加异常值
    raw_data[0, 5, 10] = 2000  # 异常高值
    raw_data[1, 8, 20] = 1000  # 异常低值

    # 创建分析器
    analyzer = MatrixAnalyzer(raw_data)

    # 检测异常值
    outliers = analyzer.find_outliers(threshold=3.0, method='std')
    print(f"\n检测到异常值数量: {np.sum(outliers)}")
    print(f"异常值位置:")

    # 显示异常值位置
    outlier_positions = np.where(outliers)
    for row, col in zip(outlier_positions[0], outlier_positions[1]):
        print(f"  行 {row}, 列 {col}")

    # 获取统计数据并显示
    stats = analyzer.calculate_statistics()
    display = DynamicRangeDisplay(rows=16, cols=36)
    display.show_dynamic_range_test(
        bin_number=9,
        avg_data=stats['avg'],
        max_data=stats['max'],
        min_data=stats['min'],
        std_data=stats['std']
    )


def main():
    """主函数"""
    print("\n")
    print("╔" + "═" * 78 + "╗")
    print("║" + " " * 20 + "Raw Data Matrix Analyzer V2.0" + " " * 29 + "║")
    print("║" + " " * 78 + "║")
    print("║" + " " * 78 + "║")
    print("╚" + "═" * 78 + "╝")

    while True:
        print("\n请选择要运行的示例:")
        print("  1. 简单的动态范围测试显示")
        print("  2. 使用矩阵分析器")
        print("  3. 自定义数据显示")
        print("  4. 异常值检测")
        print("  5. 运行所有示例")
        print("  0. 退出")

        choice = input("\n请输入选项 (0-5): ").strip()

        if choice == '1':
            example_1_simple_display()
        elif choice == '2':
            example_2_with_analyzer()
        elif choice == '3':
            example_3_custom_data()
        elif choice == '4':
            example_4_outlier_detection()
        elif choice == '5':
            example_1_simple_display()
            input("\n按回车键继续...")
            example_2_with_analyzer()
            input("\n按回车键继续...")
            example_3_custom_data()
            input("\n按回车键继续...")
            example_4_outlier_detection()
        elif choice == '0':
            print("\n谢谢使用！再见！")
            break
        else:
            print("\n无效的选项，请重新选择。")

        if choice in ['1', '2', '3', '4']:
            input("\n按回车键返回主菜单...")


if __name__ == "__main__":
    main()
