from collections import Counter

# count the number of char in the string
def frequency_counting(s):
    char_counter = [0]*300
    seen = [0]*300
    result =[]
    s = list(s)
    for ch in s :
        val = ord(ch)
        char_counter[val] += 1
        #print(val)
    for ch in s :
        val = ord(ch)
        if seen[val] == 0 :
            #print(f"char : {ch} and freequency {char_counter[val]}")
            seen[val] = 1
            result.append((ch,char_counter[val]))
    print(result)       
    #return result


#frequency_counting("rokonabcadbsc")


# find two val that sum is equal to the targe .
def two_sum(nums,target) :
    seen = {}
    for idx , val in enumerate(nums) :
        if target - val in seen :
            return (seen[target-val] , idx)
        seen[val] = idx
    return None
#nums  = [1,3,4,3,2]
#print(f"nums : {nums} and two sum {two_sum(nums,6)}")



# retrun first unique character in the string.
def first_unique_char(s) :
    frequency = Counter(s)
    for i , ch in enumerate(s) :
        if frequency[ch] == 1 :
            return i
    return -1
    
#print(f"first unique char {first_unique_char("rokonforman")}")


def subarray_sum(nums, k):
    count = 0
    prefix_sum = 0
    freq = {0:1}
    for num in nums:
        prefix_sum += num
        if prefix_sum - k in freq:
            count += freq[prefix_sum - k]
        freq[prefix_sum] = freq.get(prefix_sum, 0) + 1
    return count

print(subarray_sum([1,1,1], 2))  # 2 ([1,1] twice)





