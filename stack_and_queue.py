def is_valid_parentheses(s) :
    st = []
    n = len(s)
    if n % 2 != 0 :
        return False
    for idx , ch in enumerate(s) :
        if ch in "({[" :
            st.append(ch) 
        else :
            if ch == ')' or ch == '}' or ch == ']' :
                if len(st) == 0 :
                    return False
                else :
                    st_top = st.pop()
                    if (st_top == '(' and ch == ')') or (st_top == '{' and ch == '}') or (st_top == '[' and ch ==']') :
                        continue
                    else :
                        st.append(st_top)
    if len(st) == 0 :
        return  True
    else :
        return False
s = "({)})"
#print(f"balanced parentheses {is_valid_parentheses(s)}")



'''
Next Greater Element . 
array           : 2,1,2,4,3
monotonic stack : 4,2,4,-1,-1
'''
def next_greater_element(nums) :
    res = [-1] * len(nums)
    stack = []
    for i in range(len(nums)) :
        
        while stack and nums[i] > nums[stack[-1]] :
            idx = stack.pop()
            res[idx] = nums[i]
        stack.append(i)
    return res
#print(next_greater_element([2,1,2,4,3]))




'''
Min stack is a one kind of stack where push,pop,top,getMin in O(1)
'''
class MinStack :
    def __init__(self) :
        self.stack = []
        self.min_stack = []
    def push(self,x) :
        self.stack.append(x)
        if not self.min_stack or x <= self.min_stack[-1] :
            self.min_stack.append(x)
    def pop(self) :
        if self.stack[-1] == self.min_stack[-1] :
            self.min_stack.pop()
        return self.stack.pop()
    def getMin(self) :
        return self.min_stack[-1]
    def top(self) :
        return self.stack[-1]
        
'''    
# demo
s = MinStack()
s.push(3); s.push(5); s.push(2)
print(s.getMin())  # 2
s.pop()
print(s.getMin())  # 3
print(s.top())
'''

from collections import deque
def max_sliding_window(nums,k) :
    dq = deque()
    res = []
    ct = 0
    for i , val in enumerate(nums) :
        #print(dq)
        if i == 0 :
            dq.append(i)
        else :
            st_top = dq.pop()
            dq.append(st_top)
            while len(dq) != 0 :
                if val >= nums[st_top] :
                    dq.pop()
                    if len(dq) != 0 :
                        st_top = dq.pop()
                        dq.append(st_top)
                else :
                    break
            dq.append(i)
        ct += 1
        if ct == k :
            mx_index = dq.popleft()
            if mx_index == i   - k + 1 :
                res.append(nums[mx_index])
            elif mx_index > i - k + 1 :
                res.append(nums[mx_index])
                dq.appendleft(mx_index)
            ct -= 1
    return res

#print(max_sliding_window([8,3,5,-3,5,3,6,7], 3))  


'''
Implement Queue using 2 stacks :
'''
class MyQueue :
    def __init__(self) :
        self.in_stack = []
        self.out_stack = []
    def push(self,x) :
        self.in_stack.append(x)
    def peek(self) :
        if not self.out_stack :
            while self.in_stack :
                self.out_stack.append(self.in_stack.pop())
        return self.out_stack[-1]
    def pop(self) :
        self.peek()
        return self.out_stack.pop()
    
    def empty(self) :
        return not self.in_stack and not self.out_stack


'''
q = MyQueue()
q.push(1); q.push(2)
print(q.peek())  # 1
print(q.pop())   # 1
print(q.empty()) # False
'''

'''
given an array find the next smaller element for each entry
'''
def next_smaller_element(nums) :
    n = len(nums)
    res = [-1] * len(nums)
    stack = []
    for i  , val in enumerate(nums) :
        if i == 0 :
            stack.append(i)
        else :
            while val < nums[stack[-1]] and len(stack) != 0 :
                res[stack[-1]] = i
                stack.pop()
            stack.append(i)
    return res
'''
nums = [1,2,1,3,2,3]
res = next_smaller_element(nums)
print(nums)
print(res)
for j , i in enumerate(res) :
    if i != -1 :
        print(nums[j] , " next smaller ",nums[i])

'''














































