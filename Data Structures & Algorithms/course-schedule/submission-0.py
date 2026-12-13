class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
       #so basically I just check if there is a closed loop formed in a directed graph with nodes as the course and  [a,b] b would point to a for 'b' prerequisite of 'a'  

        graph=defaultdict(list)
        indeg=[0]*numCourses
        for a,b in prerequisites:
            graph[b].append(a)
            indeg[a]+=1
        q=deque(i for i in range(numCourses) if indeg[i]==0)
        taken=0
        while q:
            course=q.popleft()
            taken+=1
            for nxt in graph[course]:
                indeg[nxt]-=1
                if indeg[nxt]==0:
                    q.append(nxt)
        return taken==numCourses