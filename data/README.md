# 数据目录

本目录用于存放实验所需的数据附件，包括：

- `road_network_adj.json`：课程路网邻接表。
- `exp1_network.png`：课程网络图。
- `edges.csv`：整理后的路网边表，可选。
- 算法运行结果和核验截图。

当前已提供 `road_network_adj.json` 的自建版本，依据课程路网图整理。该文件包含
21 个结点、29 条唯一连接；与任务书标注的 24 条边仍有数量差异，后续需要以教师
数据或课堂说明为准。

其余权重文件：

- `road_network_time_adj.json`：时间权。
- `road_network_length_bridge_adj.json`：长度权加桥梁附加代价。
- `road_network_length_blind12_adj.json`：长度权加盲区①、②。
- `road_network_time_blind123_adj.json`：时间权加盲区①、②、③。
