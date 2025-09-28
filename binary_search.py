from collections import deque

def binary_search(nums,target,low , high) :

    mid = (low + high) // 2
    if nums[mid] == target :
        return mid
    if low > high : 
        return -1 
    if nums[mid] < target :
        low = mid + 1 
    else :
        high = mid - 1
    return binary_search(nums,target,low,high)

def lower_bound(nums,target) :
#return the index if value at index is greater or equal target .
    lo = 0 
    hi = len(nums) - 1
    while lo < hi :
        mid = (lo + hi)//2
        if nums[mid] < target :
            lo = mid + 1 
        else :
            hi = mid
    return lo 

def upper_bound(nums,target) :
#return the index if value at the index is strictly greater or equal target .
    lo = 0 
    hi = len(nums) - 1
    while lo < hi :
        mid = (lo + hi)//2
        if nums[mid] <=  target :
            lo = mid + 1
        else :
            hi = mid 
    return lo 


def count_occurance_in_sorted_array(nums) :
    di = {} 
    for value in nums :
        di[value] = upper_bound(nums,value) - lower_bound(nums,value)
    return di
    

def reverse_array(nums) :
    left = 0 
    right = len(nums) - 1
    while left < right :
        nums[left] , nums[right] = nums[right] , nums[left]
        left += 1
        right -= 1
    return nums






nums =  [1,2,3,4,5,7,8,9]
print(f"print the list : {nums}")

print(f"found 9 in the list at index {binary_search(nums,9,0,len(nums) - 1) } ") 
    
print(f" upper bound of 3 is {upper_bound(nums,3)}")
print(f" lower bound of 3 is {lower_bound(nums,3)}")
 
print(f" occurance of every value {count_occurance_in_sorted_array(nums)}")

    
print(f" print list {nums}")
print(f" print reverse list {reverse_array(nums)}")




# now reverse string :
# string are immutable so we need to convert it to list first .

def reverse_string(s) :   
    s = list(s)
    left , right = 0 , len(s) - 1
    while left < right :
        s[left] , s[right] = s[right] , s[left] 
        left += 1
        right -= 1
     
    s = "".join(s)
    return s 
    
def palindrom_checking(s) :
    s = list(s)
    left , right = 0, len(s) - 1 
    while left < right :
        if s[left] != s[right] :
            return False
        left += 1
        right -= 1
    return True 
    
def two_sum_sorted(arr , target) :
    left , right = 0 , len(arr) - 1 
    while left < right :
        s = arr[left] + arr[right]
        if s == target :
            return [left , right]
        if s < target :
            left += 1
        else :
            right -= 1
    return None 



def move_zeros_at_the_end(nums) :
    zero_count = 0 
    new_list =[]
    for val in nums :
        if val != 0 :
            new_list.append(val) 
        else :
            zero_count += 1
    while zero_count != 0 :
        new_list.append(0)
        zero_count -= 1
    return new_list
    
def remove_duplicates(nums) :
    nums.sort()
    print(nums)
    new_list =[]
    previous = None 
    for current_val in nums :
        if current_val != previous :
            new_list.append(current_val)
        previous = current_val
    return new_list
    
def max_sum_subarray(arr , k) :
    max_sum = 0
    last_index_of_window = -1
    current_sum = 0
    ct = 0 
    for idx , val in enumerate(arr) : 
        ct += 1
        current_sum += val
        if ct == k :
            if current_sum > max_sum :
                max_sum = current_sum
                last_index_of_window = idx
                
            ct -= 1
            current_sum -= arr[idx - k + 1]
            
                #index :0,1,2,3,4,5,6,7
                #value :9,6,3,6,7,8,4,1
        
    return max_sum , last_index_of_window
           

def longest_substring_without_repeating_chars(s) :
    print(s)
    
def compute_longest_prefix_equal_suffix_length(s) :
    s  = list(s)
    longest_prefix_equal_suffix_length = [0] * len(s)
    length = 0 
    i = 1 
    while i < len(s) :
        if s[length] == s[i] :
            longest_prefix_equal_suffix_length[i] = length + 1
            length += 1
            i += 1
        else :
            if length != 0 :
                length = longest_prefix_equal_suffix_length[length-1]
            else :
                longest_prefix_equal_suffix_length[i] = 0
                i += 1
                
    return longest_prefix_equal_suffix_length
    
def pattern_matching_kmp(s,p) :
    print(s)
    print(p)
    i , j = 0  , 0 
    new_s = list(s)
    new_p = list(p)
    longest_prefix_equal_suffix_length = compute_longest_prefix_equal_suffix_length(p)
    print(f"longest prefix equal suffix length : {longest_prefix_equal_suffix_length}")
    while i < len(new_s) :
        if new_s[i] == new_p[j] :
            i += 1
            j += 1
        if j == len(new_p) :
            print(f"patter {p} found ")
            print(f"matching start from index : {i - j }")
            j = longest_prefix_equal_suffix_length[j-1]
        
        elif i < len(new_s) and new_s[i] != new_p[j] :
            if j != 0 :
                j = longest_prefix_equal_suffix_length[j-1]
            else :
                i += 1
    
    
    
    
    
    
    
    
    
    
    
    
        

s  = "abcddcba"

reverse_string(s)
print(f"palindrom checking of {s}")
print(f"palindrom checking {palindrom_checking(s)}")

arr = [1,2,3,4,5,6,7,8,9,10]
print(f"for target 20 two sum sorted is {two_sum_sorted(arr,20)}")

arr2 = [0,1,2,9,7,3,0,8,0,12,13]
print(f"print arr2 : {arr2}")
print(f"after moveing zeros at the end : {move_zeros_at_the_end(arr2)}")

print(f"after removed duplicates {remove_duplicates(arr2)}")




print(f"maximum sum subarray size k : {max_sum_subarray(arr,3)}")
print(arr)


print(f"pattern matching using KMP ")
pattern_matching_kmp("ababababcd","abababcd")






