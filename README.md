# CodePilot · 任务轨迹分析

给 mini-SWE-agent 的轨迹加一个离线统计入口。用它核对任务执行了多少轮、模型提出了多少个工具动作、耗费多少，以及最终如何退出。

## 快速开始

需要 Python 3.10 或更高版本。在仓库根目录执行：

```powershell
python -m pip install -e .
mini-summary path/to/trajectory.json
```

输入已有的轨迹 JSON，输出消息角色计数、动作数、模型调用次数、成本和退出状态。摘要省略对话正文和命令参数。没有记录的指标显示为 `null`。

实现见 [trajectory_summary.py](src/minisweagent/run/utilities/trajectory_summary.py)。项目来源见 [CODEPILOT.md](CODEPILOT.md)，许可见 [LICENSE.md](LICENSE.md)。
