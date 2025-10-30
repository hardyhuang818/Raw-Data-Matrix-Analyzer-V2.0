# Raw Data Matrix Analyzer V2.0
### 基于Syna Test studio（TS6) 测试的log分析工具，仅个人学习，分析log数据使用。
原始数据矩阵分析工具，用于分析和显示矩阵数据的统计信息。

## 功能特性

- **动态范围测试显示**：支持显示矩阵数据的平均值、最大值、最小值和标准差
- **彩色表格输出**：使用不同颜色区分不同统计指标
- **多Bin支持**：支持多个测试Bin的数据分析

## 使用方法

```python
from dynamic_range_display import DynamicRangeDisplay

# 创建显示对象
display = DynamicRangeDisplay()

# 显示动态范围测试结果
display.show_dynamic_range_test(bin_number=7, data=your_data)
```

## 项目结构

```
├── README.md
├── dynamic_range_display.py  # 动态范围测试显示模块
├── matrix_analyzer.py         # 矩阵数据分析模块
└── requirements.txt           # 项目依赖
```

## 依赖

- Python 3.6+
- numpy
- colorama (用于终端彩色输出)

## 安装

```bash
pip install -r requirements.txt
```

## 许可证

MIT License
