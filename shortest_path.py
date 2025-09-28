import heapq

def shortest_path(graph,source) :
    INF = 2**31 - 1
    heap = []
    dist = [INF] * len(graph)
    dist[source] = 0
    heapq.heappush(heap,(dist[source],source))
    
    while len(heap) != 0 :
        print("start an iteration")
        dst , u = heapq.heappop(heap)
        print(f"dst = {dst} , u = {u}")
        
        for v,d in graph[u] :
            print(f"d = {d} , v = {v}")
            if dst + d < dist[v] :
                dist[v] = dst + d 
                heapq.heappush(heap,(dist[v],v)) 
        print("end an iteration")
        
    print(dist)

graph = [[] , [[2,3] , [3,1] ] , [[1,3] , [4,1]] , [[1,2],[4,1]] , [[3,1], [2,1]] ]
#shortest_path(graph,1)
            
def networkDelayTime(times, n , k):
    graph = [[] for _ in range(n+1)]
    for u,v,t in times :
        graph[u].append([v,t])
    
    INF = 2**31 -1
    delay = [INF]*(n+1)
    
    heap = []
    delay[k] = 0
    heapq.heappush(heap,(0,k))

    while len(heap) != 0 :
        D , u = heapq.heappop(heap)
        for v , t in graph[u] :
            if D + t < delay[v] :
                delay[v] = D + t
                heapq.heappush(heap,(delay[v],v))
    d = -1
    print(delay)
    for i in range(1 , n + 1) :
        if delay[i] == INF :
            return -1
        d = max(d,delay[i])
    return d   
times = [[1,2,1],[2,3,1],[1,4,4],[3,4,1]]
n = 4
k = 1

#networkDelayTime(times,n,k)


import heapq
def minCost_to_connect_points(points) :
    n = len(points)
    parent = list(range(n)) 
    rank = [0] * n
    def find(x) :
        while x != parent[x] :
            x = parent[x]
        return x
    def union(a,b) :
        ra , rb = find(a) , find(b) 
        if ra == rb  :
            return False 
        if rank[ra] > rank[rb] :
            parent[rb] = ra
        elif rank[ra] < rank[rb] :
            parent[ra] = rb
        else :
            parent[rb] = ra
            rank[ra] += 1
        return True
        
    #points = [[0,0],[2,2],[3,3],[2,4],[4,2]]
    graph = [[]  for _ in range(len(points))]
    edges = []
    for i in range(len(points)) :
        for j in range(len(points)) :
            if i != j :
                manhatton_distance = abs(points[i][0] - points[j][0]) + abs(points[i][1] - points[j][1])
                graph[i].append([j,manhatton_distance])
                graph[j].append([i,manhatton_distance]) 
                edges.append([i,j,manhatton_distance])
    edges.sort(key= lambda x : x[2])
    print(edges)

    minimum_spanning_tree = []
  
    s = 0
    for u,v,d in edges :
        if not union(u,v) :
            continue
        
        minimum_spanning_tree.append([u,v])
        
        #s += abs(points[u][0] - points[v][0]) + abs(points[u][1] - points[v][1])
        s += d
        print(f" u = {u} , v = {v} , d = {s}")
       
    print(f"minimum spanning tree {minimum_spanning_tree}")
    print(s)
   
points = [[0,0],[2,2],[3,3],[2,4],[4,2]]

minCost_to_connect_points(points)

parent = list(range(n))
print(f"parent {parent}")


    
    
    
'''
1. middle ware create kora 
2. RPC
3. open mp
4. open acc
5. MPI utilize kore ekta project banate hobe .
middle ware er control amar kache thakbe . jokhon ekta request a available hardware utilize kore kaj korbe.

1. hardware ke parallize kora hoise kina .


'''
    

    
