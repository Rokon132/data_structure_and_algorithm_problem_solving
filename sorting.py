def selection_sort(nums) :
    min_index = -1
    length = len(nums)
    for i in range(length) :
        min_index = i
        for j in range(i+1,length) :
            if nums[min_index] > nums[j] :
                min_index = j
        nums[i] , nums[min_index] = nums[min_index] , nums[i]
    print(f"sorted  : {nums}")
    return nums


def buble_sort(nums) :
    n = len(nums) 
    for i in  range(n) :
        for j in range(1,n-i) :
            if nums[j] < nums[j-1] :
                nums[j] , nums[j-1] = nums[j-1] , nums[j]
                
    print(nums)
    return nums
 
def insertion_sort(nums) :
    n = len(nums)
    for i in range(n) :
        key = nums[i] 
        j = i - 1
        while j>=0 and key < nums[j] :
            nums[j+1] = nums[j]
            j -= 1
        nums[j+1] = key
    print(f"insertion sort {nums} ")
    return nums

def merge(nums ,left,mid,right) :
    nums1 = nums[left:mid+1]
    nums2 = nums[mid+1:right+1]
    
    i = 0 
    j = 0
    idx = left
    while i < len(nums1) and j < len(nums2) : 
        if nums1[i] <= nums2[j] :
            nums[idx] = nums1[i]
            i += 1
        else :
            nums[idx] = nums2[j]
            j += 1
        idx += 1
    while i < len(nums1) :
        nums[idx] = nums1[i]
        i += 1
        idx += 1
    while j < len(nums2) :
        nums[idx] = nums2[j]
        j += 1
        idx += 1
    return nums
            
            
            
        
def merge_sort(nums,left,right) :
    
    while left < right :
        mid = (left + right )//2    
        merge_sort(nums,left,mid)
        merge_sort(nums,mid+1,right)
        return merge(nums,left,mid,right)


def quick_sort(nums) :
    if len(nums) <= 1 :
        return nums
    pivot = nums[len(nums)//2]
    left = [x for x in nums if x < pivot]
    middle = [x for x in nums if x == pivot]
    right = [x for x in nums if x > pivot]
    return quick_sort(left) + middle + quick_sort(right)
    


nums = [9,8,7,6,-4,4,3,-10,1]
#selection_sort(nums)
#buble_sort(nums)
#insertion_sort(nums)
print(f"merge sort {merge_sort(nums,0,len(nums)-1)}")
print(f"quick sort {quick_sort(nums)}")
