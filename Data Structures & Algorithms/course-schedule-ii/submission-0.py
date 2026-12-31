class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        res=[]
        graph=[[]for _ in range(numCourses)]
        indegree=[0]*numCourses
        for pre in prerequisites:
            graph[pre[1]].append(pre[0])
            indegree[pre[0]]+=1
        queue=deque()
        for i in range(numCourses):
            if indegree[i]==0:
                queue.append(i)
        while queue:
            curr=queue.popleft()
            res.append(curr)
            for next_course in graph[curr]:
                indegree[next_course]-=1
                if indegree[next_course]==0:
                    queue.append(next_course)
        if len(res)==numCourses:
            return res
        return []
        