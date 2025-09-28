
from collections import deque

dq = deque()
dq.append(1)
dq.append(2)
dq.append(3)
dq.append(4)
dq.append(5)
dq.append(6)
dq.append(7)

print(dq)

dq.pop()
print(dq)

dq.popleft()
print(dq)
dq.appendleft(1)
print(dq)


def max_sliding_window(nums,k) :
    dq = deque()
    ct = 0
    result = []
    for idx , value in enumerate(nums) :
        ct += 1
        if len(dq) != 0 :
            current_right = dq.pop()
        else :
            dq.append(idx)
            current_right = dq.pop()   

        if value > nums[current_right] :
            dq.append(current_right)
            while nums[current_right] <= value and len(dq) != 0 :
                dq.pop()
                if len(dq) != 0 : 
                    current_right = dq.pop()
                    dq.append(current_right)
                else :
                    break
            dq.append(idx)
        else :
            if (idx != 0) and (nums[current_right] != value) :
                dq.append(current_right)
            dq.append(idx)        
        if ct == k :
            ct  -= 1
        
            temp = dq.popleft()
            dq.appendleft(temp)
            result.append(nums[temp])
            if temp + k - 1 <= idx :
                dq.popleft()
            
        
    return result 


arr = [1,2,1,-1,-2,4,5,7]
k = 3
print(arr)
print(f"max sliding window {max_sliding_window(arr,k)}")
                

def binary_search(nums,idx,target,low,high) :
     
    mid = (low + high)  // 2
    if (nums[mid] == target) :
        return mid
    if low >= high :
        return -1
    if nums[mid] < target :
        low = mid + 1
    else :
        high = mid - 1
    return binary_search(nums,idx,target,low,high)

def twoSum(nums, target):
    """
    :type nums: List[int]
    :type target: int
    :rtype: List[int]
    """
    left = 0 
    right = 0
    numbers = {}
    for idx , val in enumerate(nums) :
        numbers[idx] = val
    
    sorted_numbers = sorted(numbers.items() , key = lambda item : item[1])
    
    sorted_dict = dict (sorted_numbers)
    
    
    for idx , value in enumerate(nums) :
        another_idx = binary_search(sorted_dict ,idx,target-value,0,len(nums)-1)
        if another_idx != -1  and idx != another_idx:
            return [idx,another_idx]
    
        
nums = [2,7,11,15]
target = 17


print(twoSum(nums,target))
    
    
    
    
    
    
    
    
    
    
    
    
    
    
