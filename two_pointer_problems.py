
# find a subarray of size k which sum is maximum : 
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
 







def compute_longest_prefix_equal_suffix_length(s) :
    new_s = list(s)
    length = 0
    i = 1
    result = [0] * len(s)
    
    while i < len(s) :
        if new_s[i] == new_s[length] :
            result[i] = length + 1
            i += 1
            length += 1
        else :
            if length != 0 :
                length = result[length - 1]
            else :
                i += 1
    return result 
# pattern matching algorithm kmp : 
def pattern_matching_kmp(text , pattern) :
    new_text = list(text)
    new_pattern = list(pattern)
    longest_prefix_equal_suffix_length = compute_longest_prefix_equal_suffix_length(pattern)
    print(longest_prefix_equal_suffix_length) 
    i = j = 0 
    while i < len(text) :
        if new_text[i] == new_pattern[j] :
            i += 1
            j += 1
        if j == len(pattern) :
            print(f"pattern {pattern} found and start index {i - j}")
            j = longest_prefix_equal_suffix_length[j-1]
        elif i  < len(text) and new_text[i] != new_pattern[j] :
            if j != 0 :
                j = longest_prefix_equal_suffix_length[j-1]
            else :
                i += 1
        
        
        
# find longest substring without repeating (brute force way )      
def longest_substring_without_repeating(text) :
    new_text = list(text)
    i = 0 
    max_length = 0
    st_indx = 0
    max_string = ""
    while i < len(text) :
        j = i 
        substring = ""
        seen = [-1] * 300
        while j < (len(text)) :
            char_val = ord(new_text[j])
            if seen[char_val] == -1 :
                substring += new_text[j]
                if len(substring) > max_length :
                    max_length = len(substring) 
                    st_indx = i
                    max_string = substring
            else : 
                break
            j += 1
            seen[char_val] = 1
        i += 1
    print(max_string)
    print(max_length)
    print(f"start index {st_indx}")
# complexity O(n*n) 
# find longest substring without repeating 
def optimized_longest_substring_without_repeating(text) :
    left = right = 0 
    seen = [-1] * 300
    txt = list(text)
    print(f"text : {text}")
    while right < len(text) :
        char_val = ord(text[right])
        if seen[char_val] == -1 :
            seen[char_val] = right
        else :
            left = seen[char_val] + 1
            seen[char_val] = right
        right += 1
    print(f"index {left} to {right-1}")

# find the minimum subarray which sum is greater than the target 
def min_subarray_sum_greater_than_target(arr , target) :
    left = right = 0 
    current_sum = 0 
    min_length = 100007
    st_index = -1 
    end_index = -1
    while 1 :
        print(f"left : {left} and right {right} and current_sum {current_sum}")
        if current_sum < target and right < len(arr) :
            current_sum += arr[right]
            right += 1
        elif current_sum >= target :
            if right - left < min_length :
                #update
                min_length = right - left 
                st_index = left 
                end_index = right - 1
            current_sum -= arr[left]
            left += 1
            if current_sum < target and right == len(arr) :
                break
    print(f"subarray length : {min_length} and start index : {st_index} and end index {end_index} ")



# find the maximum average subarray of size k . where I find max sum obiviously there is maximum average :
def max_sum_subarray(arr , k) :
    max_sum = -1000007
    st_index = -1
    end_index = -1
    right = 0 
    current_sum = 0
    ct = 0
    while right < len(arr) :
        current_sum += arr[right] 
        right += 1
        ct += 1
        if ct == k :
            if max_sum < current_sum :
                max_sum = current_sum 
                st_index = right - k 
                end_index = right - 1
            current_sum -= arr[right - k]
            ct -= 1
            
    print(f" max_sum {max_sum} and index {st_index} to {end_index}")
  

def longest_subarray_of_1_after_flipping_at_most_k_zeros(arr,flipped_zeros) :
    k = flipped_zeros
    max_length = 0
    st_index = -1
    end_index = -1
    right = left = 0
    while right < len(arr) and left <= right :
        if arr[right] == 1 :
            right += 1
        else :
            if k != 0 :
                k -= 1
                right += 1
            else :
                if arr[left] == 0 :
                    if k < flipped_zeros :
                        k += 1
                left += 1
                
        if right - left > max_length :
            max_length = right - left
            st_index = left
            end_index = right - 1
    
    print(f"max length = {max_length} , index {st_index} to {end_index}")    
        

txt = "abcdaegklmb"
print(txt)
optimized_longest_substring_without_repeating(txt)



arr =          [2,3,1,2,4,3]
target = 7 
print(arr)
min_subarray_sum_greater_than_target(arr , target)
max_sum_subarray(arr , 2)


arr2 = [1,1,1,0,0,0 , 1,1,1,1,0,1,1,1,1,1]
print(arr2)
longest_subarray_of_1_after_flipping_at_most_k_zeros([0,0,1,1,0,0,1,1,1,0,1,1,0], 3) 
