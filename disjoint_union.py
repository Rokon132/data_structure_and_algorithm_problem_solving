def disjoint_union()
    n = 5
    rank = [0] * n
    parent = list(range(n))
    def find(x) :
        whild x != parent[x]
            x = parent[x]
        return x

    def union(a,b) :
        ra , rb = find(a) , find(b)
        if ra == rb :
            return False
        if rank[ra] > rank[rb] :
            parent[rb] = ra
        elif rank[ra] < rank[rb] :
            parent[rb] = ra
        else :
            parent[rb] = ra
        return True

    spanning_tree = []
    for u,v , d in edges :
        if union(u,v) :
            spanning_tree.append(u,v)
