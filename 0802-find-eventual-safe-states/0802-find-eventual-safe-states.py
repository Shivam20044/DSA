from collections import deque
class Solution(object):
    def dfs(self,v,visited,path_vis,is_safe,graph):
        visited[v]=1
        path_vis[v]=1
        for adj in graph[v]:
            if visited[adj]==0:
                ans=self.dfs(adj,visited,path_vis,is_safe,graph)
                if ans==False:
                    return False
            elif path_vis[adj]==1:
                return False
        is_safe[v]=1
        path_vis[v]=0
        return True

        pass
    def eventualSafeNodes(self, graph):
        """
        :type graph: List[List[int]]
        :rtype: List[int]
        """
        n=len(graph)
        visited=[0 for _ in range(n)]
        path_vis=[0 for _ in range(n)]
        is_safe=[0 for _ in range(n)]
        for v in range(0,n):
            if visited[v]==0:
                self.dfs(v,visited,path_vis,is_safe,graph)
        result=[]
        for i in range(n):
            if is_safe[i]==1:
                result.append(i)
        return result
