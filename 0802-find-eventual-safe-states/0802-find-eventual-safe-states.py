from collections import deque
class Solution(object):
    def eventualSafeNodes(self, graph):
        """
        :type graph: List[List[int]]
        :rtype: List[int]
        """
        indegree=[0]*len(graph)
        rev_adj_list=[[]for _ in range(len(graph))]
        for i in range(len(graph)):
            for j in graph[i]:
                rev_adj_list[j].append(i)
                indegree[i]+=1
        queue=deque()
        result=[]
        for i in range(len(indegree)):
            if indegree[i]==0:
                queue.append(i)
        while queue:
            terminal=queue.popleft()
            result.append(terminal)
            for adj in rev_adj_list[terminal]:
                indegree[adj]-=1
                if indegree[adj]==0:
                    queue.append(adj)
        result=sorted(result)
        return result
