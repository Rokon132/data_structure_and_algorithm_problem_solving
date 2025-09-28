def prefix_sum(nums) :
    result = []
    current_sum  = 0
    for val in nums :
        current_sum += val
        result.append(current_sum)
    print(f"nums       : {nums}")
    print(f"prefix sum : {result}")
    
    return result
    
def range_sum(prefix , left , right) :
    if left == 0 :
        return prefix[right]
    return prefix[right] - prefix[left - 1]
    
#kadan's algorithm (maximum subarray sum ) .
def kadane_algorithm(nums) :
    max_ending_here = max_so_far = nums[0]
    st_index = 0
    end_index = 0
    max_st_index = 0
    max_end_index = 0
    for idx , val in enumerate(nums[1:]) :
        
        if val  > max_ending_here + val :   
            max_ending_here = val
            st_index = idx + 1
            end_index = idx + 1
        else :
            max_ending_here += val
            end_index = idx + 1
        
        #max_ending_here = max(val , max_ending_here + val)
        if max_ending_here > max_so_far :
            max_so_far = max_ending_here
            max_st_index = st_index
            max_end_index = end_index
        
        #max_so_far = max(max_so_far , max_ending_here)
    print(f"max sum : {max_so_far} and subarray index {max_st_index} to {max_end_index}")
    return max_so_far


def kadane_min_algorithm(nums) :
    min_ending_here = min_so_far  = nums[0]
    
    for val in nums[1:] :
        min_ending_here = min(val , min_ending_here + val)
        min_so_far = min(min_so_far , min_ending_here)
    return min_so_far
    
def max_circular_subarray(arr) :
    total_sum = sum(arr)
    max_normal = kadane_algorithm(arr)
    min_sub = kadane_min_algorithm(arr)
    print(f"min_sub {min_sub}")
    if max_normal < 0 :
        return max_normal
    return max(max_normal , total_sum - min_sub)


# implement equilibrium index 
# index i such that sum of the left side = sum of the right side . return all such indices
#
def find_equilibrium_indices(nums) :
    prefix = prefix_sum(nums)
    left_sum = right_sum = 0 
    for idx ,val in enumerate(nums) :
        
        if idx == 0 :
            right_sum = range_sum(prefix,idx + 1 ,len(nums)-1)
        elif idx == len(nums) -1 :
            left_sum = range_sum(prefix,0 , idx-1)    
        else :
            left_sum = range_sum(prefix,0 , idx-1)
            right_sum = range_sum(prefix,idx+1 , len(nums)-1)
        
        print(f"left sum {left_sum} and right sum {right_sum}")
        if left_sum == right_sum :
            
            print(f"left_sum {left_sum} = right_sum {right_sum} at index :{idx}")
        left_sum = right_sum = 0



#find length of the longest subarray with sum ≤ k (hint: prefix sum + two pointers).

def longest_subarray_sum_less_or_equal_than_k(nums,k) :
    current_sum = 0
    st_index = -1
    end_index = -1
    max_length = 0
    print(nums)
    print(f"target {k} ")
    left = right = 0
    while 1 :
        if right < len(nums) :
            current_sum += nums[right]
            right += 1
        
        if current_sum <= k :
           if right - left > max_length :
                max_length = right - left
                st_index = left 
                end_index = right - 1
        else :
            current_sum -= nums[left]
            left += 1
        
        if right == len(nums) and current_sum <= k :
            if right - left > max_length :
                max_length = right - left 
                st_index = left 
                end_index = right - 1
            break
    
    print(f" max_length {max_length} and st_index {st_index} and end_index {end_index} ")
    
    
    
    
    
    
    
    
    
    
    
    
    




#nums = [2,4,6,8,10]
#prefix = prefix_sum(nums)
#print(f"range sum {range_sum(prefix,1,3)}")
#print("kadane algorithm ")
#print(f"kadans algo:{kadane_algorithm([-2,1,-3,4,-1,2,1,-5,4])}")

#print(f"max circular subarray : {max_circular_subarray([5,-3,5])}")

#find_equilibrium_indices([1,2,3,4,3,2,1])   

longest_subarray_sum_less_or_equal_than_k([2,3,1,2,4,3],9)


