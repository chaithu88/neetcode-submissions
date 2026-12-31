class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        adj=[[] for _ in range(n)]
        visit=[False]*n
        for u,v in edges:
            adj[u].append(v)
            adj[v].append(u)
        def bfs(node):
            queue=deque([node])
            visit[node]=True
            while queue:
                curr=queue.popleft()
                for nei in adj[curr]:
                    if not visit[nei]:
                        visit[nei]=True
                        queue.append(nei)
        res=0
        for node in range(n):
            if not visit[node]:
                bfs(node)
                res+=1
        return res