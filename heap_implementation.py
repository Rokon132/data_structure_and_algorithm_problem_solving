class my_heap :
    def __init__(self) :
        self.arr = [0]
        self.first_free_index = 1
    def insert(self,val) :
        self.arr.append(val)
        i  = self.first_free_index
        self.first_free_index += 1
        par = i // 2
        while self.arr[par] > self.arr[i] and i >= 1 :
        
            self.arr[par],self.arr[i] = self.arr[i] , self.arr[par]
            i = par
            par = i // 2
    def pop_element(self) :
        res = self.arr[1]
        self.arr[1] = self.arr[self.first_free_index-1]
        self.first_free_index -= 1
        par = 1
        left , right = par*2 , par*2 + 1
        if left >= self.first_free_index :
            
            return res
        elif right >= self.first_free_index :
            if self.arr[1] > self.arr[left] :
                self.arr[1] , self.arr[left] = self.arr[left] , self.arr[1]
            return res
        while self.arr[par] >= self.arr[left] or self.arr[par] >= self.arr[right] :
            if self.arr[left] <= self.arr[right] :
                self.arr[par] , self.arr[left] = self.arr[left] , self.arr[par]
                par = left 
                left,right = par*2 , par*2 + 1
            else :
                self.arr[par] , self.arr[right] = self.arr[right] , self.arr[par]
                par = right
                left , right = par*2 , par*2 + 1
            if left >= self.first_free_index or right >= self.first_free_index :    
                break
        return res 
    def get_min(self) :
        return self.arr[1]
    def print_heap(self) :
        for i in range(1, self.first_free_index ) :
            print(self.arr[i])

'''
h1 = my_heap()
nums = [5,3,8,1,2,7,4,6,9]
for val in nums :
    h1.insert(val)

h1.print_heap()

#print(f"min value {h1.get_min()}")

for i in nums :    
    print(f"pop element {h1.pop_element()}")        

print("after poping")
h1.print_heap()
        
'''

'''
now I will use python built in heap data stracture and it's function

'''
import heapq

nums = [5,3,8,1,2,7,4,6,9]
#heapify convert a list to heap
heapq.heapify(nums) 

print(nums)
#insert element :
heapq.heappush(nums,0)
print(nums)
#pop an element from heap
print(heapq.heappop(nums))
print(nums)

# k largest numbers 
def k_largest(nums,k) :
    return heapq.nlargest(k,nums)
print(f" k_largest numbers : {k_largest([3,1,5,12,2,11],3)}")

def kth_largest(nums , k) :
    return heapq.nlargest(k,nums)[-1]

def kth_smallest(nums, k):
    return heapq.nsmallest(k, nums)[-1]

print(kth_smallest([7,10,4,3,20,15], 3))  # 7
print(kth_largest([7,10,4,3,20,15], 3))   # 10






























        
        
        
        
