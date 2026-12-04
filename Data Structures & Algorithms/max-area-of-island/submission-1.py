class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        lastRow = len(grid)
        lastCol = len(grid[0])
        visited = set()
        result = 0
        def dfs(r,c):
            if (r < 0 or r == lastRow or
            c < 0 or c == lastCol or
            grid[r][c] == 0 or (r,c) in visited
            ):
                return 0
            visited.add((r,c))
            return (1 + dfs(r-1,c) + 
                        dfs(r+1,c) + 
                        dfs(r,c-1) + 
                        dfs(r,c+1))

        for row in range(lastRow):
            for col in range(lastCol):
                result = max(result,dfs(row, col))
            
        return result


            
