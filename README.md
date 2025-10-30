# Raw Data Matrix Analyzer V2.0
### 基于Syna Test studio（TS6) 测试的log分析工具，仅个人学习，分析log数据使用。
原始数据矩阵分析工具，用于分析和显示矩阵数据的统计信息。

## 功能特性

### 矩阵数据分析
- **动态范围测试显示**：支持显示矩阵数据的平均值、最大值、最小值和标准差
- **彩色表格输出**：使用不同颜色区分不同统计指标
- **多Bin支持**：支持多个测试Bin的数据分析

### 文件重复查找（新增）
- **智能文件搜索**：支持递归搜索指定目录及其子目录
- **重复文件检测**：使用哈希算法（MD5/SHA1/SHA256）精确识别重复文件
- **多种过滤选项**：支持按文件扩展名、文件大小范围过滤
- **详细报告生成**：显示重复文件组、浪费的存储空间，并可导出文本报告
- **彩色终端输出**：友好的用户界面，清晰展示扫描结果
- **Windows 11 优化**：专门针对Windows 11系统优化

## 使用方法

### 矩阵数据分析

```python
from dynamic_range_display import DynamicRangeDisplay

# 创建显示对象
display = DynamicRangeDisplay()

# 显示动态范围测试结果
display.show_dynamic_range_test(bin_number=7, data=your_data)
```

### 文件重复查找器

#### 方式1：交互式命令行使用

```bash
python file_duplicate_finder.py
```

按照提示输入：
- 要扫描的目录路径
- 是否递归扫描子目录
- 文件扩展名过滤（可选）

#### 方式2：编程方式使用

```python
from file_duplicate_finder import FileDuplicateFinder

# 创建查找器实例
finder = FileDuplicateFinder(hash_algorithm='md5')

# 扫描目录（支持多种过滤选项）
finder.scan_directory(
    directory=r'C:\Users\YourUsername\Documents',
    recursive=True,                    # 递归扫描子目录
    file_extensions=['.jpg', '.png'],  # 只扫描指定类型（可选）
    min_size=1024,                     # 最小文件大小（字节，可选）
    max_size=100*1024*1024             # 最大文件大小（字节，可选）
)

# 查找重复文件
duplicates = finder.find_duplicates()

# 显示结果
finder.display_duplicates(duplicates)

# 生成报告（可选）
if duplicates:
    finder.generate_report(duplicates, 'duplicate_report.txt')
```

#### 常见使用场景

**查找重复的图片文件：**
```python
finder = FileDuplicateFinder()
finder.scan_directory(
    r'C:\Users\YourUsername\Pictures',
    recursive=True,
    file_extensions=['.jpg', '.jpeg', '.png', '.gif']
)
duplicates = finder.find_duplicates()
finder.display_duplicates(duplicates)
```

**查找重复的视频文件：**
```python
finder = FileDuplicateFinder(hash_algorithm='sha256')
finder.scan_directory(
    r'C:\Users\YourUsername\Videos',
    recursive=True,
    file_extensions=['.mp4', '.avi', '.mkv'],
    min_size=10*1024*1024  # 至少10MB
)
duplicates = finder.find_duplicates()
finder.display_duplicates(duplicates)
```

**查找重复的文档：**
```python
finder = FileDuplicateFinder()
finder.scan_directory(
    r'C:\Users\YourUsername\Documents',
    recursive=True,
    file_extensions=['.doc', '.docx', '.pdf', '.txt']
)
duplicates = finder.find_duplicates()
finder.display_duplicates(duplicates)
finder.generate_report(duplicates, 'duplicate_documents.txt')
```

## 项目结构

```
├── README.md
├── dynamic_range_display.py    # 动态范围测试显示模块
├── matrix_analyzer.py          # 矩阵数据分析模块
├── example.py                  # 矩阵分析器使用示例
├── file_duplicate_finder.py    # 文件重复查找器模块（新增）
├── example_file_finder.py      # 文件查找器使用示例（新增）
└── requirements.txt            # 项目依赖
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
