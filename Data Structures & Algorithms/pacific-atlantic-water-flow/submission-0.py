class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        if not heights or not heights[0]:
            return []
        res=[]
        rows=len(heights)
        cols=len(heights[0])
        dir=[(0,1),(1,0),(-1,0),(0,-1)]
        pacific=[[False]*cols for _ in range(rows)]
        atlantic=[[False]*cols for _ in range(rows)]
        def dfs(i,j,prev,ocean):
            if (i<0 or i>=rows or j<0 or j>=cols):
                return
            if heights[i][j]<prev or ocean[i][j]:
                return 
            ocean[i][j]=True
            for dr,dc in dir:
                dfs(i+dr,j+dc,heights[i][j],ocean)
        for i in range(rows):
            dfs(i,0,0,pacific)
        for j in range(cols):
            dfs(0,j,0,pacific)
        for i in range(rows):
            dfs(i,cols-1,0,atlantic)
        for j in range(cols):
            dfs(rows-1,j,0,atlantic)
        for i in range(rows):
            for j in range(cols):
                if pacific[i][j] and atlantic[i][j]:
                    res.append([i,j])
        return res
