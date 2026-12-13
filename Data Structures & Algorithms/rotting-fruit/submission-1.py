class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        #if 2-> rotten 1-> fresh 0->empty
        #I need it to recursively check if the adjacent nodes to a rotten node are fresh
        #dfs. If node 1 exists in grid[r][c]
        #if 2 then call the conditions 
        #a condition is needed for when deadlock is reached 
        rows, cols=len(grid),len(grid[0])
        q=deque()
        fresh=0
        for r in range(rows):
            for c in range(cols):
                if grid[r][c]==2:
                    q.append((r,c))
                elif grid[r][c]==1:
                    fresh+=1
        
        minutes=0
        dirs=[(1,0),(-1,0),(0,1),(0,-1)]
        while q and fresh>0:
            for _ in range(len(q)):
                r,c=q.popleft()
                for dr, dc in dirs:
                    nr, nc=r+dr,c+dc
                    if 0<=nr<rows and 0<=nc<cols and grid[nr][nc]==1:
                        grid[nr][nc]=2
                        fresh-=1
                        q.append((nr,nc))
            minutes+=1
        return minutes if fresh==0 else -1


                        
                

                
                
