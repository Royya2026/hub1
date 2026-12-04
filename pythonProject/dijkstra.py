import sys
import json
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

base_path = Path(__file__).resolve().parent
json_path = base_path.parent / "data" / "road_network_adj.json"
print(json_path)
with open(json_path, "r", encoding="utf-8") as file:
    graph = json.load(file)

start = "S"
target = "T"

distances = {node: float("inf") for node in graph}
previous = {node: None for node in graph}

distances[start] = 0.0
queue = [(0.0, start)]
visited = set()

round_number = 0
while queue:
    queue.sort()
    current_distance, current = queue.pop(0)
    if current in visited:
        continue
    if current_distance != distances[current]:
        continue
    visited.add(current)
    round_number += 1
    print("本轮处理：", current, current_distance)

    print("\n轮次：", round_number)
    print("已确定集合：", sorted(visited))
    print("距离标号：", distances)
    print("前驱：", previous)
    print("优先队列：", queue)
    if current == target:
        print("已到达终点，停止搜索")
        break

    for neighbor, weight in graph[current].items():
        temporary_distance = round(current_distance + weight, 2)
        if temporary_distance < distances[neighbor]:
            distances[neighbor] = temporary_distance
            previous[neighbor] = current
            queue.append((temporary_distance, neighbor))

if distances[target] == float("inf"):
    print("\n无法从起点到达终点")
else:
    path = []
    current = target

    while current is not None:
        path.append(current)
        current = previous[current]

    path.reverse()

    print("\n最短路径：", " → ".join(path))
    print("总权值：", round(distances[target], 2))
