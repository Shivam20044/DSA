from collections import deque
class Solution(object):
    def findCheapestPrice(self, n, flights, src, dst, k):
        """
        :type n: int
        :type flights: List[List[int]]
        :type src: int
        :type dst: int
        :type k: int
        :rtype: int
        """
        adj_list=[[]for _ in range(n)]
        for s,d,p in flights:
            adj_list[s].append([d,p])
        distance=[float('inf')for _ in range(n)]
        distance[src]=0
        queue=deque()
        queue.append([0,src,0]) #[step,node,cost]
        while queue:
            step,node,cost=queue.popleft()
            for des,price in adj_list[node]:
                new_cost=cost+price
                if new_cost<distance[des]:
                    new_step=step+1
                    if new_step==k+1:
                        if des != dst:
                            continue
                    distance[des]=new_cost
                    queue.append([new_step,des,new_cost])
        if distance[dst]==float('inf'):
            return -1
        return distance[dst]

