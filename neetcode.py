def topKFrequent( nums, k) :
    count_hash =[0]*10007
    vis = [0]*10007
    for val in nums :
        count_hash[val] += 1
    new_arr = []
    for val in nums :
        if vis[val] == 0 :
            new_arr.append([val,count_hash[val]])
            vis[val] = 1
    new_arr.sort(key= lambda item: item[1],reverse=True)
    res = []
    
    for i in range(k):
        res.append(new_arr[i][0])
    return res
#print(topKFrequent([1,2,2,3,3,3],2))



def longestConsecutive(nums):
    l , r = 0 , 1
    if len(nums) == 0 :
        return 0
    nums.sort()
    print(nums)
    print(set(nums))
    new_nums = list(set(nums))
    print(new_nums)
    previous = nums[0]
    mx_length = 0
    while r < len(nums) :
        
        if previous + 1 == nums[r] :
            if r - l + 1 > mx_length :
                mx_length = r-l + 1
            previous = nums[r]
            r += 1
            
        else :
            previous = nums[r]
            l = r 
            r += 1
   
    return mx_length

#print(longestConsecutive([-1,0]))




def isPalindrome( s):
    strs =""
    for ch in s :
        if (ch>='0' and ch<'9') or (ch >= 'A' and ch <='Z') or(ch >= 'a' and ch<='z') :
            strs = strs + ch
    l,r = 0,len(strs)-1
    print(strs)
    while l < r :
        ch_l = strs[l].upper()
        ch_r = strs[r].upper()
        if ch_l != ch_r :
            return False
        l += 1
        r -= 1
            
    return True

#print(isPalindrome("Was it a car or a cat I saw?"))

#def three_sum(nums) :


def get_max_area(nums) :
    max_from_left =[0]*10007
    max_from_right = [0]*10007
    mx_l = 0
    max_from_left[0]  = 0
    for i , val in enumerate(nums) :
        if val > nums[mx_l] :
            max_from_left[i] = i
            mx_l = i
        else :
            max_from_left[i] = mx_l
    idx = len(nums)-1
    max_from_right[idx] = idx
    mx_r = idx 
    while idx >=0 :
        if nums[idx] > nums[mx_r] :
            max_from_right[idx] = idx
            mx_r = idx
        else :
            max_from_right[idx] = mx_r
        idx -= 1
    idx = 0
    max_area = 0 
    for i in range(len(nums)) :
        
        print(max_from_left[i])
    print("***********")
    for i in range(len(nums)) :
        
        print(max_from_right[i])
    print("******")
    while idx < len(nums) :
        l = max_from_left[idx]
        r = max_from_right[idx]
        area = (r-l)*min(nums[l],nums[r])
        print("r = " , r , " l=",l," area=",area," max_area=",max_area)
        max_area = max(max_area,area)
        
        idx+= 1
    print(max_area)



nums = [1,7,2,5,4,7,3,6]
#get_max_area(nums)
def get_max_area_2(nums) :
    i ,j = 0,len(nums) -1 
    max_area = 0
    while i < j :
        max_area = max(max_area , (j-i)*min(nums[i],nums[j]))
        if nums[i] <= nums[j] :
            i += 1
        else : 
            j -= 1

    print(max_area)
    return max_area
nums = [1,2,1]
#get_max_area_2(nums)
'''
Trapping Rain Water
'''
def trap_water(nums) :
    prefix_max=[0]*1007
    suffix_max = [0]*1007 
    idx = 0 
    mx = 0
    while idx+1 < len(nums) :
        if nums[idx] > mx :
            prefix_max[idx+1] = nums[idx]
            mx = nums[idx]
        else :
            prefix_max[idx+1] = mx
        idx += 1
    idx = len(nums) - 1
    
    mx = 0
    while idx-1 >= 0 :
        if nums[idx] > mx :
            suffix_max[idx-1] = nums[idx]
            mx = nums[idx]
        else :
            suffix_max[idx-1] = mx
        idx -= 1
    
    for i in range(len(nums)) :
        print(prefix_max[i])
    print("*******")
    for i in range(len(nums)) :
        print(suffix_max[i])
    water = 0 
    for i in range(len(nums)) :
        min_height = min(prefix_max[i] , suffix_max[i] ) 
        if   min_height - nums[i] > 0:
            water += min_height - nums[i]
    print("water : " , water)
    
nums = [0,2,0,3,1,0,1,3,2,1]
#trap_water(nums)
        

def three_sum(nums) :
    nums.sort()
    res = []
    dictionary  = {}
    for i in range(len(nums)):
        if i > 0 and nums[i] == nums[i-1] :
            continue
        
        for j in range(i+1,len(nums)):
            for k in range(j+1,len(nums)):
                if nums[i] + nums[j] + nums[k] > 0:
                    break
                elif nums[i] + nums[j] + nums[k] == 0 :
                    if dictionary[f"{nums[i]}{nums[j]}{nums[k]}"] != 1 : 
                        res.append([nums[i],nums[j],nums[k]])
                        dictionary[f"{nums[i]}{nums[j]}{nums[k]}"] = 1
                    print(i," ",j," ",k)
                    print(nums[i],nums[j],nums[k])
                    print("*********")
                    break
    new_res = []
    flag = 0
    
    for item in res :
        if item[0] ==0 and item[1] == 0 and item[2] == 0 :
            if flag == 0 :
                new_res.append(item)
                flag = 1
        else :
            new_res.append(item)

            

    return new_res  



#nums=[-1,0,1,0]
#nums = [1,0,0,0]
nums = [0,-1,0,-1,2]
#three_sum(nums)




def get_two_sum(nums,st_idx,target):
    print(nums)
    ans = []
    l , r = st_idx , len(nums) -1 
    while l < r :
        if nums[l] + nums[r] == target :
            ans.append([l,r])
            l += 1
            r -= 1
        elif nums[l] + nums[r] > target :
            r -= 1
        else :
            l += 1
    
    if len(ans) == 0 :
        return [[-1,-1]]
    else :
        return ans
def get_three_sum(nums) :
    nums.sort()
    res = []
    for i , val in enumerate(nums) :
        print(i," *******")
        if i >  0 and nums[i-1] == val :
            continue
        ans = get_two_sum(nums,i+1, 0 - val)
        for item in ans :
            a,b = item
            print("-->" ,i," " , a , " " , b)
            if a != -1 and b != -1 :
                print("????")
                res.append([val,nums[a],nums[b]])
        print("########")
        unique_res = [list(t) for t in set(map(tuple,res))]
    return unique_res 

nums=[-1,0,1,2,-1,-4]
#nums = [0,0,0,0]
#nums = [-1,-1,0,1]
nums = [1,2,3]
#print(get_three_sum(nums))



def reverse_number( x:int):
    print(x)
    
    flag = 1
    if x < 0 :
        flag = 0
        n = -1*x
    else:
        n = x
    res = []
    
    print(n)
    while n>0 :
        res.append(n%10)
        n = n//10
    print(res)
    number = 0
    for i , v in enumerate(res) :
        
        if i == 0 :
            number = v
        elif i > 0 :
            number += v
        if i != len(res) -1 :
            number *= 10
    
    if flag == 1 :
        return number
    else :
        return (-1*number)
        
        
        
#print(reverse_number(-1234))






from collections import deque
grid=[[2,1,1],[0,1,1],[1,0,1]]

def orangesRotting( grid ) :
    n , m = len(grid) , len(grid[0])
    vis = [[0]*m for _ in range(n)]
 

    def isValid(x,y) :
        if x < 0 or x >= n or y < 0 or y >= m :
            return False 
        if grid[x][y] == 0 :
            return False
        if vis[x][y] == 1 :
            return False 
        return True
    def bfs() :
        dq = deque()
        for i in range(n) :
            for j in range(m) :
                if grid[i][j] == 2 :
                    dq.append([i,j])
        if len(dq) == 0 :
            ct = -1
            return
        dq.append([])
        curr = 0
        while len(dq) != 0 :
            cell = dq.popleft()
            if len(cell) == 0 :
                if len(dq) == 0 :
                    if curr == 0 :
                        curr = -1 
                    break
                curr += 1
                dq.append([])
                continue
            x,y = cell[0],cell[1]
            
            if isValid(x+1,y) :
                dq.append([x+1,y])
                grid[x+1][y] = 2
            if isValid(x-1,y) :
                dq.append([x-1,y])
                grid[x-1][y] = 2
            if isValid(x,y+1) :
                dq.append([x,y+1])
                grid[x][y+1] = 2
            if isValid(x,y-1) :
                dq.append([x,y-1])
                grid[x][y-1] = 2
            vis[x][y] = 1
        return curr

    res = bfs()
    print(res)



orangesRotting(grid)



