# class Solution(object):
#     # def findOrder(self, numCourses, prerequisites):
#     #     """
#     #     :type numCourses: int
#     #     :type prerequisites: List[List[int]]
#     #     :rtype: List[int]
#     #     """
from collections import deque
class Solution(object):
    def findOrder(self, numCourses, prerequisites):
        """
        :type numCourses: int
        :type prerequisites: List[List[int]]
        :rtype: bool
        """
        adj_list=[[]for _ in range(numCourses)]
        indegree=[0]*(numCourses)
        for j, k in prerequisites:
            adj_list[j].append(k)
            indegree[k]+=1
                
        queue=deque()
        result=[]
        for i in range(0,len(indegree)):
            if indegree[i]==0:
                queue.append(i)
        while queue:
            val=queue.popleft()
            result.append(val)
            for adj in adj_list[val]:
                
                indegree[adj]-=1
                if indegree[adj]==0:
                    queue.append(adj)
        if len(result)==numCourses:
            return result[::-1]
        else:
            return []       