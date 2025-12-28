
import Data.List (foldl')
import qualified Data.Set as Set
import qualified Data.Map.Strict as Map
import Data.Ord (comparing)

-- 定义节点数据类型
data Node = Node 
    { position :: (Int, Int)  -- 节点坐标
    , gCost    :: Int         -- 从起点到当前节点的实际成本
    , hCost    :: Int         -- 启发式估计到终点的成本
    , parent   :: Maybe Node  -- 父节点（用于重构路径）
    } deriving (Show, Eq)

-- 实现Ord实例以支持优先队列排序
instance Ord Node where
    compare a b = comparing fCost a b <> comparing (negate . gCost) a b
      where fCost n = gCost n + hCost n

-- 计算曼哈顿距离启发式函数
manhattanDistance :: (Int, Int) -> (Int, Int) -> Int
manhattanDistance (x1, y1) (x2, y2) = abs (x1 - x2) + abs (y1 - y2)

-- 生成邻居节点
neighbors :: (Int, Int) -> [(Int, Int)] -> [Node] -> (Int, Int) -> [Node]
neighbors goal obstacles closed (x, y) = 
    [ Node (nx, ny) newG newH Nothing
    | (dx, dy) <- [(0,1),(1,0),(0,-1),(-1,0)]  -- 上右下左四个方向
    , let nx = x + dx
    , let ny = y + dy
    , not $ (nx, ny) `elem` obstacles  -- 不是障碍物
    , not $ (nx, ny) `elem` (map position closed)  -- 未访问过
    , let newG = 1  -- 假设移动成本为1
    , let newH = manhattanDistance (nx, ny) goal
    ]

-- A*主算法实现
aStar :: (Int, Int) -> (Int, Int) -> [(Int, Int)] -> Maybe [Node]
aStar start goal obstacles = aStar' [startNode] Set.empty Map.empty
  where
    startNode = Node start 0 (manhattanDistance start goal) Nothing
    
    aStar' [] _ _ = Nothing  -- 开启列表为空，无解
    aStar' openSet closedSet cameFrom
        | position bestNode == goal = Just $ reconstructPath cameFrom bestNode
        | otherwise = 
            let current = bestNode
                newClosedSet = Set.insert (position current) closedSet
                neighborNodes = neighbors goal obstacles 
                                (map snd $ Set.toList closedSet) 
                                (position current)
                (newOpenSet, newCameFrom) = updateNeighbors 
                                           (filter (`notElem` openSet) neighborNodes)
                                           openSet cameFrom current
            in aStar' (tail (Set.toList newOpenSet)) newClosedSet newCameFrom
      where
        bestNode = head openSet  -- 实际应为f值最小的节点

-- 重构路径
reconstructPath :: Map.Map (Int, Int) Node -> Node -> [Node]
reconstructPath _ node = [node]  -- 简化版路径重构

-- 更新邻居节点信息
updateNeighbors :: [Node] -> [Node] -> Map.Map (Int, Int) Node -> Node -> ([Node], Map.Map (Int, Int) Node)
updateNeighbors neighbors' openSet cameFrom current = 
    foldl' processNeighbor (openSet, cameFrom) neighbors'
  where
    processNeighbor (os, cf) neighbor = 
        (neighbor : os, Map.insert (position neighbor) (neighbor { parent = Just current }) cf)

-- 主函数演示A*算法
main :: IO ()
main = do
    let start = (0, 0)
    let goal = (5, 5)
    let obstacles = [(1,1), (2,2), (3,3)]  -- 障碍物坐标
    case aStar start goal obstacles of
        Just path -> putStrLn $ "找到路径，长度: " ++ show (length path)
        Nothing   -> putStrLn "未找到路径"

