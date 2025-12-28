
import heapq
import math
from typing import List, Tuple, Set, Dict, Optional

class Node:
    """A*算法节点类"""
    def __init__(self, position: Tuple[int, int], g_cost: float = 0, h_cost: float = 0, parent=None):
        self.position = position  # 节点坐标 (x, y)
        self.g_cost = g_cost      # 从起点到当前节点的实际成本
        self.h_cost = h_cost      # 启发式估计到终点的成本
        self.f_cost = g_cost + h_cost  # 总成本
        self.parent = parent      # 父节点

    def __lt__(self, other):
        """用于优先队列排序"""
        if self.f_cost == other.f_cost:
            return self.g_cost > other.g_cost  # 如果f值相同，优先选择g值较大的(鼓励探索新节点)
        return self.f_cost < other.f_cost

    def __eq__(self, other):
        return self.position == other.position

    def __hash__(self):
        return hash(self.position)

    def __repr__(self):
        return f"Node(pos={self.position}, g={self.g_cost:.1f}, h={self.h_cost:.1f}, f={self.f_cost:.1f})"


class AStarPathfinder:
    """A*寻路算法实现类"""
    
    def __init__(self, grid: List[List[int]]):
        """
        初始化A*寻路器
        :param grid: 二维网格地图，0表示可通行，1表示障碍物
        """
        self.grid = grid
        self.rows = len(grid)
        self.cols = len(grid[0]) if grid else 0
        
    def heuristic(self, pos1: Tuple[int, int], pos2: Tuple[int, int]) -> float:
        """
        计算启发式距离(使用欧几里得距离)
        :param pos1: 起始位置
        :param pos2: 目标位置
        :return: 估计距离
        """
        return math.sqrt((pos1[0] - pos2[0])**2 + (pos1[1] - pos2[1])**2)
    
    def get_neighbors(self, node: Node) -> List[Node]:
        """
        获取节点的邻居节点
        :param node: 当前节点
        :return: 邻居节点列表
        """
        neighbors = []
        x, y = node.position
        
        # 八个方向的移动(包括对角线)
        directions = [
            (0, 1), (1, 0), (0, -1), (-1, 0),  # 上右下左
            (1, 1), (1, -1), (-1, -1), (-1, 1)  # 对角线方向
        ]
        
        for dx, dy in directions:
            new_x, new_y = x + dx, y + dy
            
            # 检查边界
            if 0 <= new_x < self.rows and 0 <= new_y < self.cols:
                # 检查是否为障碍物
                if self.grid[new_x][new_y] == 0:
                    # 计算移动成本(对角线移动成本为√2≈1.414)
                    move_cost = 1.0 if abs(dx) + abs(dy) == 1 else 1.414
                    g_cost = node.g_cost + move_cost
                    h_cost = self.heuristic((new_x, new_y), self.goal)
                    neighbors.append(Node((new_x, new_y), g_cost, h_cost))
                    
        return neighbors
    
    def reconstruct_path(self, node: Node) -> List[Tuple[int, int]]:
        """
        重构路径
        :param node: 终点节点
        :return: 完整路径坐标列表
        """
        path = []
        current = node
        while current:
            path.append(current.position)
            current = current.parent
        return path[::-1]  # 反转路径(从起点到终点)
    
    def find_path(self, start: Tuple[int, int], goal: Tuple[int, int]) -> Optional[List[Tuple[int, int]]]:
        """
        执行A*寻路算法
        :param start: 起点坐标
        :param goal: 终点坐标
        :return: 路径坐标列表或None(无路径)
        """
        self.goal = goal
        
        # 检查起点和终点是否有效
        if (not (0 <= start[0] < self.rows and 0 <= start[1] < self.cols) or
            not (0 <= goal[0] < self.rows and 0 <= goal[1] < self.cols) or
            self.grid[start[0]][start[1]] == 1 or self.grid[goal[0]][goal[1]] == 1):
            return None
            
        # 初始化开放列表(优先队列)和关闭集合
        open_list: List[Node] = []
        closed_set: Set[Tuple[int, int]] = set()
        
        # 创建起始节点并加入开放列表
        start_node = Node(start, 0, self.heuristic(start, goal))
        heapq.heappush(open_list, start_node)
        
        while open_list:
            # 取出f值最小的节点
            current_node = heapq.heappop(open_list)
            
            # 如果到达目标节点
            if current_node.position == goal:
                return self.reconstruct_path(current_node)
            
            # 将当前节点加入关闭集合
            closed_set.add(current_node.position)
            
            # 检查所有邻居节点
            for neighbor in self.get_neighbors(current_node):
                # 如果邻居已在关闭集合中，跳过
                if neighbor.position in closed_set:
                    continue
                
                # 检查是否已在开放列表中
                existing_node = None
                for node in open_list:
                    if node.position == neighbor.position:
                        existing_node = node
                        break
                
                if existing_node is None:
                    # 邻居不在开放列表中，添加它
                    neighbor.parent = current_node
                    heapq.heappush(open_list, neighbor)
                elif neighbor.g_cost < existing_node.g_cost:
                    # 找到更优路径，更新节点
                    existing_node.g_cost = neighbor.g_cost
                    existing_node.f_cost = existing_node.g_cost + existing_node.h_cost
                    existing_node.parent = current_node
        
        # 未找到路径
        return None


def print_grid_with_path(grid: List[List[int]], path: List[Tuple[int, int]], 
                        start: Tuple[int, int], goal: Tuple[int, int]):
    """
    在网格上打印路径
    :param grid: 原始网格
    :param path: 路径坐标列表
    :param start: 起点
    :param goal: 终点
    """
    # 创建网格副本用于显示
    display_grid = [row[:] for row in grid]
    
    # 标记路径
    for pos in path:
        if pos != start and pos != goal:
            display_grid[pos[0]][pos[1]] = 2  # 路径用2表示
    
    # 标记起点和终点
    display_grid[start[0]][start[1]] = 'S'
    display_grid[goal[0]][goal[1]] = 'G'
    
    # 打印网格
    symbols = {0: '.', 1: '#', 2: '*', 'S': 'S', 'G': 'G'}  # .空地 #障碍 *路径 S起点 G终点
    for row in display_grid:
        print(' '.join(symbols.get(cell, str(cell)) for cell in row))


def main():
    """主函数-演示A*算法"""
    # 创建测试网格 (0=可通行, 1=障碍物)
    grid = [
        [0, 0, 0, 0, 1, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 1, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 1, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 1, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 1, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 1, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 1, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 1, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
    ]
    
    # 定义起点和终点
    start = (0, 0)
    goal = (7, 6)
    
    print("A*寻路算法演示")
    print("=" * 30)
    print("网格说明: .空地 #障碍 S起点 G终点 *路径")
    print("原始网格:")
    print_grid_with_path(grid, [], start, goal)
    
    # 创建A*寻路器并查找路径
    pathfinder = AStarPathfinder(grid)
    path = pathfinder.find_path(start, goal)
    
    if path:
        print(f"\n找到路径! 路径长度: {len(path)}")
        print("路径坐标:", path)
        print("\n带路径的网格:")
        print_grid_with_path(grid, path, start, goal)
    else:
        print("\n未找到路径!")


if __name__ == "__main__":
    main()

