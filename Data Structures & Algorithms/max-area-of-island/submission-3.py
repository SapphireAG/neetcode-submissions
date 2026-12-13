class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        vis=set()
        max_area=0
        rows,cols=len(grid),len(grid[0])
        def dfs(r,c):
            if r<0 or r>=rows or c>=cols or c<0 or grid[r][c]!=1 or (r,c) in vis:
                
                return 0
            vis.add((r,c))
            
            return (1+dfs(r-1,c)+
            dfs(r+1,c)+
            dfs(r,c+1)+
            dfs(r,c-1))
        for r in range(rows):
            for c in range(cols):
                if grid[r][c]==1 and (r,c) not in vis:
                    
                    max_area=max(max_area,dfs(r,c))
                    vis.add((r,c))
        return max_area
#check if the given element is in the visited set if yes then check whether it
