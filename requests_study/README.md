# 第2周任务：数据处理与API封装

## 项目文件说明

- `nba.csv`: 原始 NBA 球员数据集（包含 `age` 等核心字段）
- `data_processor.py`: 数据处理脚本，用于筛选年龄大于 35 岁的球员数据
- `data_gt_35.csv`: 脚本运行后自动生成的筛选结果文件
- `api_utils.py`: 封装的天气 API 请求工具模块（包含 `get_weather()` 函数）

## ️ 运行与使用方法

### 1. 筛选 NBA 球员数据

在终端中执行以下命令，即可根据条件筛选并生成 `data_gt_35.csv`：

```bash
python data_processor.py
```

### 2. 调用天气 API

在 Python 环境或自定义脚本中，调用封装好的天气函数获取实时气象数据：

```python
from api_utils import get_weather

# 获取北京（经纬度: 39.90, 116.40）的当前天气
weather = get_weather(39.90, 116.40)
print("当前温度:", weather["current_weather"]["temperature"], "°C")
```

## 学习目标达成

- 熟练使用 Pandas 进行数据读取、条件筛选与导出
- 将 API 请求逻辑封装为高内聚、低耦合的函数
- 实践模块化代码组织，提升代码复用性与可维护性
