from collections import deque 

class TreeNode :
    def __init__(self,val) :
        self.data = val
        self.left = None
        self.right = None

class Binary_Search_Tree :
    def __init__(self) :
        self.root = None
    
    def add(self,rt,val) :
        if rt == None :
            return TreeNode(val)            
        if val <= rt.data :
        
            rt.left = self.add(rt.left,val)
            
        else :
            
            rt.right = self.add(rt.right,val)
        return rt
    

    def search(self,rt,val) :
        if rt == None :
            return
        if rt.data == val :
            print("Found")
        if val < rt.data :
            self.search(rt.left,val)
        else :
            self.search(rt.right,val)
    
    def get_right_successor(self,rt) :
        if rt.left == None :
            return rt.data 
        return self.get_right_successor(rt.left)
    def delete_in_bst(self,rt,val) :
        if rt == None :
            return
        if  val < rt.data :
            rt.left = self.delete_in_bst(rt.left,val)
        elif val > rt.data :
            rt.right = self.delete_in_bst(rt.right,val)
        else :
            print("found")
            if rt.left == None and rt.right == None :
                rt = None
                return rt
            if rt.left == None :
                return rt.right
            elif rt.right == None :
                return rt.left
            else :
                print("%")
                new_value = self.get_right_successor(rt.right)
                rt.data = new_value
                rt.right = self.delete_in_bst(rt.right,new_value)
                
        return rt     

    def inorder(self,rt) :
        if rt == None :
            return
        self.inorder(rt.left)
        print(rt.data)
        self.inorder(rt.right)
    def inorder_traverse(self,rt,result) :
        if rt == None :
            return 
        self.inorder_traverse(rt.left,result)
        result.append(rt.data)
        self.inorder_traverse(rt.right,result)
    def preordeer(self,rt) :
        if rt == None :
            return
        print(rt.data)
        self.preorder(rt.left)
        self.preorder(rt.right)
    def postorder(self,rt) :
        if rt == None :
            return 
        self.postorder(rt.left)
        self.postorder(rt.right)
        print(rt.data)
    
    def bfs(self,rt) :
        dq = deque()
        dq.append(rt)
        level = 0
        res = []
        while dq :
            level = []
            n = len(dq)
            for _ in range(n) :
                curr_node = dq.popleft()
                level.append(curr_node.data)
                
                if curr_node.left != None :
                    dq.append(curr_node.left)
                if curr_node.right != None :
                    dq.append(curr_node.right)
            res.append(level)
        print(res)
        

    def validate_bst(self,rt) :
        result = []
        self.inorder_traverse(rt,result)
        print(result)
        pre = result[0]
        for i in range(1,len(result)) :
            if pre > result[i] :
                return False
            pre = result[i]
        return True

    def lowest_common_anchestor(self,rt,p,q) :
        if not rt or rt.data == p or rt.data == q :
            return rt 
        left = self.lowest_common_anchestor(rt.left,p,q)
        right = self.lowest_common_anchestor(rt.right,p,q)
        if left and right :
            return root 
        return left if left else right 
    def build_bst(self,nums) :
        for val in nums :
            self.root = self.add(self.root,val)
        
    def height(self,rt) :
        if rt == None :
            return  0
        left_height = self.height(rt.left)
        right_height = self.height(rt.right)
        return 1 + max(left_height,right_height)
    
    def get_height(self,rt) :
        h = self.height(rt)
        if h >= 1 :
            return h - 1
        else :
            return h
    def get_diameter(self,rt,diameter) :
        if rt == None :
            return 0
        left_height =  self.get_diameter(rt.left,diameter)
        right_height = self.get_diameter(rt.right,diameter)
        diameter = max(diameter,(left_height + right_height))
        return 1 + max(left_height,right_height)
    



nums = [5,1,3,8,4,6,12,10]
bst = Binary_Search_Tree()
bst.build_bst(nums)
#for val in nums :
#   bst.root = bst.add(bst.root,val)


#bst.inorder(bst.root)
#print(bst.search(bst.root,12))
print("*******")
#print(bst.get_right_successor(bst.root.right))


bst.root= bst.delete_in_bst(bst.root,5) 
bst.inorder(bst.root)
print("bfs") 
bst.bfs(bst.root)
print(f"is it valid binary search tree {bst.validate_bst(bst.root)}")

print(f"lowest common anchestor : {bst.lowest_common_anchestor(bst.root,1,3).data}")

#bst.get_height(bst.root)
print(f"max_height {bst.get_height(bst.root)}")
diameter  = 0
bst.get_diameter(bst.root,diameter)
print(f"diameter : {diameter}")












