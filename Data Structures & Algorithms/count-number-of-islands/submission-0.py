class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        vis=set()
        rows,cols=len(grid),len(grid[0])
        ct=0
        def dfs(r, c):
            if (r < 0 or r >= rows or c < 0 or c >= cols
                    or grid[r][c] != "1" or (r, c) in vis):
                return
            vis.add((r, c))
            dfs(r + 1, c)
            dfs(r - 1, c)
            dfs(r, c + 1)
            dfs(r, c - 1)
        for r in range(rows):
            for c in range(cols):
                if(grid[r][c]=="1" and (r,c) not in vis):
                    ct+=1
                    dfs(r,c)
        return ct
        # m=len(grid[0]) #columns 
        # n= len(grid)
        # ct=0
        # # island=[]
        # for i in range(m):
        #     for j in range(n):
        #         if (j,i) in vis and grid[j][i]=="1":
        #             continue 
        #         elif grid[j][i]==1: #not in vis is implicit from first condition

        #             vis.add((j,i))
        #             ct+=1
        #             if (j-1,i) in vis:
        #                 vis.add((j-1,i))
        #             if (j+1,i) in vis:
        #                 vis.add((j+1,i))
        #             if (j,i-1) in vis:
        #                 vis.add((j,i-1))
        #             if (j,i+1) in vis:
        #                 vis.add((j,i+1))
        # return ct