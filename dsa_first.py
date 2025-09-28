arr = [1,2,3,4,5,6,7,8,9]
print(arr) ;
arr.append(10) #add an element at the end of the list -O(1)
print(f"after appending 10 {arr}")
arr.insert(3,30)
print(f"after appending 30 at index 3 {arr}") 

print(f"poped element {arr.pop()}")

arr.remove(30) # remove first occurance 
print(f"after removing first occurance of 30 {arr}")



def find_max(arr):
    max_value = arr[0]
    for value in arr:
        if value > max_value :
            max_value = value
            
    return max_value 

print(f"find max value of an array and max value is {find_max(arr)}")




# Hashing (Dictionaries and sets)
print("Hashing (dictionaries and sets) part")

scores = {"alice":85 ,"bob":92}
print(f"print scores {scores}")

print(f"print alice score {scores["alice"]}")

#insert to dictionaries
scores["charile"] = 90
print(f"print scores after inserting chariel {scores}")



# set stores unique elements . Membership checking is done in O(1)
numbers = {1,2,2,3,4,5}
print( f"print set {numbers}") 
numbers.add(10)
print(f"print set after adding 10 {numbers}")

from collections import Counter

count = Counter("rokon")
print(count['o'])
print(type(count))
print(f"print count {count}")


def find_first_unique_character(str):
    count = Counter(str)
    for indx , ch in enumerate(str):
        if count[ch] == 1:
            return indx
        
    return -1    

print(f"find first unique character {find_first_unique_character("rokon")}")






## stack  datastructure

 

#stack with list 
stack = []
stack.append(1)
stack.append(2)
stack.append(3)
stack.append(4)
stack.append(5)
stack.append(6)
stack.append(7)
print(f"print stack {stack}")
print(f"print top element {stack.pop()}")
print(stack)



def is_matched(ch , st_top):
    if (st_top == '(' and ch == ')') or (st_top == '{' and ch == '}' ) or ( st_top == '[' and ch == ']') :
        return True
    else :
        return False



def matching_parenthesis(str):
    stack = []    
    for ch in str:
        if ch == '(' or ch == '{' or ch == '[' :
            stack.append(ch)
        else :
            st_top = stack.pop()
            if is_matched(ch,st_top) :
                continue
            else :
                break
                
    return True if len(stack) == 0 else False


print(f"is parenthesis matched : {matching_parenthesis("[({()})]")}")

def max_sliding_window(nums , k):
    max_value_index_stack = []
    max_value_index = -1
    max_value = nums[0]
    
    for i , val in enumerate(nums):
        if i < k :
            if max_value < val :
                max_value = val
                max_value_index = i
    
    max_value_index_stack.append(max_value_index)
    
    for i , val in enumerate(nums) :
        st_top = max_value_index_stack.pop()
        max_value_index_stack.append(st_top)
        
        if k + i < len(nums) :
            if i == st_top : 
                if nums[i] < nums[k+i] :
                    max_value_index_stack.append(k+i)
                else :
                    max_value_index_stack.append(i)
            else :
                if nums[st_top] < nums[k+i] :
                    max_value_index_stack.append(k+i)
                
                else :
                    max_value_index_stack.append(st_top)
    list = []
    for idx in max_value_index_stack :
        list.append(nums[idx])
        
    return list
    
nums = [1,3,-1,-3,5,3,6,7]
k = 3
print(f"max_value_index : {max_sliding_window(nums,k)}")

from collections import deque



dq = deque()

def find_max_sliding_window(nums , k) : 
    dq = deque()
    dq.append(0)
    list = []
    ct = 0 
    window = 0 
    for i in range(len(nums)):
        ct +=       1
        if len(dq) == 0 :
            dq.append(i)
        temp = dq.pop()
        flag = 0
        dq.append(temp)
        
        while nums[i] >= nums[temp]  :
            flag = 1
            if len(dq) != 0 :
                dq.pop()
                if len(dq) != 0 :
                    temp = dq.pop()
                    dq.append(temp)
            else :
                break
        
        if flag == 1 :
            dq.append(i)
        else :
            if temp != i :
                dq.append(i)
            
        
        
                
            
        if ct == k : 
            idx = dq.popleft()
            if idx > window : 
                list.append(nums[idx])
                dq.appendleft(idx)
            else :
                list.append(nums[idx])
                
            window += 1
            ct  -= 1
    return list


print(f"print maximum sliding window {find_max_sliding_window([1,-1],1)}")


def get_even_number(list) :
    new_list = []
    for value in list :
        if value % 2 == 0 :
            new_list.append(value)
        else :
            continue
    return new_list





class my_queue :
    def __init__(self) :
        self.s1 = []
        self.s2 = []
    
    
    def push(self,x) :
        self.s1.append(x)
    
    def pop(self) :
        if not self.s2 :
            while self.s1 :
                self.s2.append(self.s1.pop())
        return self.s2.pop()
        
    def peak(self) :
        if not self.s2 :
            while self.s1 :
                self.s2.append(self.s1.pop())
        return self.s2[-1]
        
        
    def empty(self) :
        return not self.s1 and not self.s2
    
        
    
    
q1 = my_queue()
    
print(f"queue is empty ? --> {q1.empty()}")
for i in range(6) :
    q1.push(i)
print(f"print q1 : {q1.s1} and {q1.s2}")


print(f"pop element from q1 : {q1.pop()}")
print(f"print q1 : {q1.s1} and {q1.s2}")









