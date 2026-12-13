class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        graph=defaultdict(list)
        indeg=[0]*numCourses
        for a,b in prerequisites:
            graph[b].append(a)
            indeg[a]+=1
        res=[]
        q=deque(i for i in range(numCourses) if indeg[i]==0)
        

        while q:
            course=q.popleft()
            res.append(course)
          
            for nxt in graph[course]:
                indeg[nxt]-=1
                if indeg[nxt]==0:
                    q.append(nxt)
                    
        return res if len(res)==numCourses else []
        