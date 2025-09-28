'''
leetcode 56. Merge Intervals :

 [[1,3],[2,6],[8,10],[15,18]]
 to sort this list of list based on the first element of each list 
 option 1 : in place sort
 intervals.sort(key = lambda x : x[0])
 options 2 : create new sorted list :
sorted_intervals = sorted(intervals,key = lambda x : x[0])

'''
def merge_interval(intervals) :
    intervals.sort(key = lambda x : x[0] )
    print(intervals)
    previous = intervals[0]
    res = []
    for i , item in enumerate(intervals) :
        if i == 0 :
            previous = intervals[i]
        else :
            if previous[1] < intervals[i][0] :
                res.append(previous)
                previous = intervals[i]
            else :
                if previous[1] <= intervals[i][1] :
                    previous[1] = intervals[i][1] 
    res.append(previous)
    print(res)


#intervals = [[1,3],[8,10],[2,6],[2,3],[15,18]]

#merge_interval(intervals)

'''
121. Best Time to Buy and Sell Stock
You are given an array prices where prices[i] is the price of a given stock on the ith day.

You want to maximize your profit by choosing a single day to buy one stock and choosing a different day in the future to sell that stock.

Return the maximum profit you can achieve from this transaction. If you cannot achieve any profit, return 0.

Example 1:

Input: prices = [7,1,5,3,6,4]
Output: 5
Explanation: Buy on day 2 (price = 1) and sell on day 5 (price = 6), profit = 6-1 = 5.
Note that buying on day 2 and selling on day 1 is not allowed because you must buy before you sell.


'''

def max_profit(prices) :
    min_idx = 0 
    min_from_left = []
    
    for i , val in enumerate(prices) :
        if val < prices[min_idx] :
            min_from_left.append(i)
            min_idx = i
        else :
            min_from_left.append(min_idx)
    print(min_from_left)
    mx_profit = 0
    for i , val in enumerate(prices) :
        if i != min_from_left[i] :
            if val >= prices[min_from_left[i]] :
                mx_profit = max(mx_profit , val - prices[min_from_left[i]])
    print(f"mx profit : {mx_profit}")
    
#prices = [7,1,5,3,6,4]
#max_profit(prices)



'''
3. Longest Substring Without Repeating Characters
Attempted
Medium
Topics
premium lock icon
Companies
Hint
Given a string s, find the length of the longest substring without duplicate characters.

 

Example 1:

Input: s = "abcabcbb"
Output: 3
Explanation: The answer is "abc", with the length of 3.
Example 2:

Input: s = "bbbbb"
Output: 1
Explanation: The answer is "b", with the length of 1.
Example 3:

Input: s = "pwwkew"
Output: 3
Explanation: The answer is "wke", with the length of 3.
Notice that the answer must be a substring, "pwke" is a subsequence and not a substring.
 

Constraints:

0 <= s.length <= 5 * 104
s consists of English letters, digits, symbols and spaces.


'''

def max_substring_without_repeating_char(s) :
    l , r = 0 , 0
    if len(s) == 1 : 
        return 1
    vis_index = [-1]*300
    mx_length = 0
    while r < len(s) :
        ch_val = ord(s[r])
        if vis_index[ch_val] == -1 :
            vis_index[ch_val] = r
            r += 1
            
        else :
            if l <= vis_index[ch_val] :
                l = vis_index[ch_val] + 1
            vis_index[ch_val] = r 
            r += 1
        mx_length = max(mx_length,r - l )
        
    print(mx_length)
s="thequickbrownfoxjumpsoverthelazydogthequickbrownfoxjumpsovert"
#max_substring_without_repeating_char("abba")

'''
Longest Repeating Character Replacement
You are given a string s consisting of only uppercase english characters and an integer k. You can choose up to k characters of the string and replace them with any other uppercase English character.

After performing at most k replacements, return the length of the longest substring which contains only one distinct character.

Example 1:

Input: s = "XYYX", k = 2

Output: 4
Explanation: Either replace the 'X's with 'Y's, or replace the 'Y's with 'X's.

Example 2:

Input: s = "AAABABB", k = 1

Output: 5
Constraints:

1 <= s.length <= 1000
0 <= k <= s.length


'''
from collections import deque
def longest_repeating_character(s,k) :
    
    l , r, mx_freequency_in_window , mx_freequent_char = 0, 0 , 1 , s[0] 
    char_count = [0]*300
    queue = deque()
    mx_window_length = 0 
    while r < len(s) and l <= r :
        print("print queue : " , queue)
        ch_val = ord(s[r])
        char_count[ch_val] += 1
        if len(queue) == 0 :
            queue.append(r) 
        else :
            temp_index = queue.pop()
            if s[temp_index] != s[r] :
                #queue.append(temp_index)
                while char_count[ord(s[temp_index])] < char_count[ch_val]:
                    #queue.pop()
                    if len(queue) == 0 : 
                        break
                    temp_index = queue.pop()
                if  char_count[ord(s[temp_index])] > char_count[ch_val] :
                    
                    queue.append(temp_index)
                    queue.append(r)
                else :
                    queue.append(r)
            else :
                queue.append(r)
                
        if len(queue) != 0 :
            temp_index = queue.popleft()
            queue.append(temp_index)
            mx_freequency_in_window = char_count[ord(s[temp_index])]
            
            changes_need = (r - l + 1)  - mx_freequency_in_window
            
            if changes_need <= k :
                mx_window_length = max(mx_window_length,r-l+1)
                char_count[ord(s[temp_index])] += changes_need
                for i in range(l,r+1):
                    if s[i] != s[temp_index] :
                        char_count[ord(s[i])] -= 1
                k -= changes_need
                r +=1 
            else :
            
                char_count[ord(s[l])] -= 1
                l += 1
                if temp_index < l :
                    queue.popleft()
            
    print(mx_window_length)
#wrong approach

#correct approach :
def longest_repeating(s,k) :
    l , mx_length , mx_freequency = 0 , 0 ,0
    char_count =[0]*26
    for r , ch in enumerate(s):
        idx = ord(ch) - ord('A')
        char_count[idx] += 1
        mx_freequency = max(mx_freequency,char_count[idx])
        while r - l + 1 - mx_freequency > k :
            char_count[ord(s[l]) - ord('A')] -= 1
            l += 1
        mx_length = max(mx_length,r - l + 1)
    print(mx_length)
        
    
    
s = "XYXY" 
k = 2
#longest_repeating(s,k)


'''
Permutation in String
You are given two strings s1 and s2.

Return true if s2 contains a permutation of s1, or false otherwise. That means if a permutation of s1 exists as a substring of s2, then return true.

Both strings only contain lowercase letters.

Example 1:

Input: s1 = "abc", s2 = "lecabee"

Output: true
Explanation: The substring "cab" is a permutation of "abc" and is present in "lecabee".

Example 2:

Input: s1 = "abc", s2 = "lecaabee"

Output: false
Constraints:

1 <= s1.length, s2.length <= 1000

'''
def permutation_in_string(s1,s2) :
    vis = [0]*300
    for ch in s1 :
        vis[ord(ch)] += 1
    temp = vis
    ct = 0
    l , r = 0 ,0 
    i = l
    while r < len(s2) and l < len(s2):
        if temp[ord(s2[r])] != 0 :
            temp[ord(s2[r])] -= 1
            r += 1
            if r - l == len(s1) :
                return True
        else :
            temp[ord(s2[l])] += 1
            l += 1
    return False
#print(permutation_in_string("acd","aaaadca"))
        
'''
 239. Sliding Window Maximum
Solved
Hard
Topics
premium lock icon
Companies
Hint
You are given an array of integers nums, there is a sliding window of size k which is moving from the very left of the array to the very right. You can only see the k numbers in the window. Each time the sliding window moves right by one position.

Return the max sliding window.

 

Example 1:

Input: nums = [1,3,-1,-3,5,3,6,7], k = 3
Output: [3,3,5,5,6,7]
Explanation: 
Window position                Max
---------------               -----
[1  3  -1] -3  5  3  6  7       3
 1 [3  -1  -3] 5  3  6  7       3
 1  3 [-1  -3  5] 3  6  7       5
 1  3  -1 [-3  5  3] 6  7       5
 1  3  -1  -3 [5  3  6] 7       6
 1  3  -1  -3  5 [3  6  7]      7
Example 2:

Input: nums = [1], k = 1
Output: [1]
 

Constraints:

1 <= nums.length <= 105
-104 <= nums[i] <= 104
1 <= k <= nums.length
'''
from collections import deque
def max_sliding_window(nums,k) :
    dque = deque()
    l, r,res = 0 , 0 , [] 
    while r < len(nums) :
        if len(dque) == 0 :
            dque.append(r) 
        else :
            temp_index = dque.pop()
            while nums[temp_index] < nums[r] and len(dque) != 0 :
                temp_index = dque.pop() 
            if nums[temp_index] > nums[r] :
                dque.append(temp_index) 
                dque.append(r) 
            else :
                dque.append(r) 
        
      
        if r - l + 1 == k :
            temp_index = dque.popleft() 
            dque.appendleft(temp_index)
            res.append(nums[temp_index])
            if l >= temp_index :
                dque.popleft()
            l += 1
        r += 1
    print(res)
nums = [1,3,-1,-3,5,3,6,7]
k = 3
#Output: [3,3,5,5,6,7]
#max_sliding_window(nums,k)        


'''
76. Minimum Window Substring
Hard
Topics
premium lock icon
Companies
Hint
Given two strings s and t of lengths m and n respectively, return the minimum window substring of s such that every character in t (including duplicates) is included in the window. If there is no such substring, return the empty string "".

The testcases will be generated such that the answer is unique.

 

Example 1:

Input: s = "ADOBECODEBANC", t = "ABC"
Output: "BANC"
Explanation: The minimum window substring "BANC" includes 'A', 'B', and 'C' from string t.
Example 2:

Input: s = "a", t = "a"
Output: "a"
Explanation: The entire string s is the minimum window.
Example 3:

Input: s = "a", t = "aa"
Output: ""
Explanation: Both 'a's from t must be included in the window.
Since the largest window of s only has one 'a', return empty string.
 

Constraints:

m == s.length
n == t.length
1 <= m, n <= 105
s and t consist of uppercase and lowercase English letters.
 

Follow up: Could you find an algorithm that runs in O(m + n) time?

 
Discover more
Coding language support
Seen this question in a real interview before?
1/5
Yes
No
Accepted
1,873,626/4.1M
Acceptance Rate
46.0%
Topics
icon
Companies
Hint 1
Hint 2


'''
def minimum_substring_window(s,t) :
    print(s)
    count_t = [0]*300
    vis  = [0] * 300
    for ch in t :
        count_t[ord(ch)] += 1
        vis[ord(ch)] += 1
    dque = deque()
    for val in count_t :
        if val != 0 :
            print(val)
    for i , ch in enumerate(s) :
        if count_t[ord(ch)] != 0 :
            dque.append(i)
    res = []
    l , r = 0 , 0 
    if len(dque) != 0 :
        print(dque)     
        l = dque.popleft()
        r = l
    else :
        return res
    
    
    ct = 0
    print("lenght of s : " , len(s))
    
    print(r) 
    min_substring=s
    while r < len(s) :
        print("left : " , l)
        print("queue : " , dque)
        
    
        if vis[ord(s[r])] != 0 :

            ct += 1
            vis[ord(s[r])] -= 1
            r += 1
            print("ct = ",ct)
            if ct == len(t) :
                
                print("match : ", s[l:r])
                if r - l < len(min_substring) :
                    min_substring = s[l:r]
                res.append(s[l:r])
                
                print(s[l] , " count " , vis[ord(s[l])])
                if len(dque) != 0 :
                    l = dque.popleft()
                    r = l
                    for i,val in enumerate(count_t) :
                        vis[i] = val
                    ct = 0
        else :
            r += 1
    print("min_substring " , min_substring)
#worng appraoch . 

#correct approach :
def min_substring_window_correct(s,t) :
    if not s or not t or len(s) < len(t) :
        return ""
    need = [0]*300 
    for ch in t :
        need[ord(ch)] += 1
    l = 0
    best_length = 100000007
    best_l = 0
    min_st =    ""
    remaining = len(t) 
    for r , ch in enumerate(s) :
        need[ord(ch)] -= 1
        if need[ord(ch)] >= 0 :
            remaining -= 1
        
        while remaining == 0 :
            if r - l + 1 < best_length :
                best_length = r - l + 1
                best_l = l
                min_st = s[best_l : best_l+best_length]
            need[ord(s[l])] += 1
            if need[ord(s[l])] > 0 :
                remaining += 1
            l += 1
        
    print(min_st)        
#s = "DUZODYXAZV"
#t = "YXZ"
s = "ADOBECODEBANC"
t = "ABC"
s = "a"
t = "b"
#min_substring_window_correct(s,t)


'''
150. Evaluate Reverse Polish Notation
Solved
Medium
Topics
premium lock icon
Companies
You are given an array of strings tokens that represents an arithmetic expression in a Reverse Polish Notation.

Evaluate the expression. Return an integer that represents the value of the expression.

Note that:

The valid operators are '+', '-', '*', and '/'.
Each operand may be an integer or another expression.
The division between two integers always truncates toward zero.
There will not be any division by zero.
The input represents a valid arithmetic expression in a reverse polish notation.
The answer and all the intermediate calculations can be represented in a 32-bit integer.
 

Example 1:

Input: tokens = ["2","1","+","3","*"]
Output: 9
Explanation: ((2 + 1) * 3) = 9
Example 2:

Input: tokens = ["4","13","5","/","+"]
Output: 6
Explanation: (4 + (13 / 5)) = 6
Example 3:

Input: tokens = ["10","6","9","3","+","-11","*","/","*","17","+","5","+"]
Output: 22
Explanation: ((10 * (6 / ((9 + 3) * -11))) + 17) + 5
= ((10 * (6 / (12 * -11))) + 17) + 5
= ((10 * (6 / -132)) + 17) + 5
= ((10 * 0) + 17) + 5
= (0 + 17) + 5
= 17 + 5
= 22
 

Constraints:

1 <= tokens.length <= 104
tokens[i] is either an operator: "+", "-", "*", or "/", or an integer in the range [-200, 200]
'''
    


def evaluate_expression(tokens) :
    stack = []
    for s in tokens :
        print(s , " >>>>>> stack", stack)
        if s in "+-*/" :
            num1 = stack.pop()
            num2 = stack.pop()
            ans = 0
            if s == "+":
                ans = num2 + num1
            elif s == "-" :
                ans = num2 - num1
            elif s == "*" :
                ans = num2 * num1
            elif s == "/" :
                print("division ",num2 ," " ,num1 ," " , num2//num1)
                if num1 < 0  or num2 < 0 :
                    if num1 < 0 and num2 < 0 :
                        num1 = (-1*num2) // (-1*num1)
                    elif num1 < 0 :
                        ans = num2 // (-1*num1)
                        ans *= -1 
                    elif num2 < 0 :
                        ans = (-1*num2) //num1
                        ans *= -1
                elif num1 == 0 :
                    continue
                else :
                    ans = num2 // num1
            stack.append(ans)
        else :
            a = int(s)
            stack.append(a)
    print(stack)
    
tokens=["10","6","9","3","+","-11","*","/","*","17","+","5","+"]
tokens=["4","-2","/","2","-3","-","-"]
#evaluate_expression(tokens


'''
74. Search a 2D Matrix
Attempted
Medium
Topics
premium lock icon
Companies
You are given an m x n integer matrix matrix with the following two properties:

Each row is sorted in non-decreasing order.
The first integer of each row is greater than the last integer of the previous row.
Given an integer target, return true if target is in matrix or false otherwise.

You must write a solution in O(log(m * n)) time complexity.

 

Example 1:
'''
def binary_search(nums,target):
    l,r = 0 , len(nums)-1
    while l < r :
        mid = (l + r)//2 
        if nums[mid] == target :
            return mid
        elif nums[mid] < target :
            l = mid + 1 
        else :
            r = mid - 1
    for i in range(l , r+1):
        if nums[i] == target :
            return i 
    return -1

def binary_search_2D_matrix(matrix,target) :
    new_list = []
    for item in matrix :
        for val in item :
            new_list.append(val)
    print(new_list)
    idx = binary_search(new_list,target) 
    print("idx : " , idx)

matrix = [[1,3,5,7],[10,11,16,20],[23,30,34,60]]
target = 3

#binary_search_2D_matrix(matrix,target)



'''
875. Koko Eating Bananas
Medium
Topics
premium lock icon
Companies
Koko loves to eat bananas. There are n piles of bananas, the ith pile has piles[i] bananas. The guards have gone and will come back in h hours.

Koko can decide her bananas-per-hour eating speed of k. Each hour, she chooses some pile of bananas and eats k bananas from that pile. If the pile has less than k bananas, she eats all of them instead and will not eat any more bananas during this hour.

Koko likes to eat slowly but still wants to finish eating all the bananas before the guards return.

Return the minimum integer k such that she can eat all the bananas within h hours.

 

Example 1:

Input: piles = [3,6,7,11], h = 8
Output: 4
Example 2:

Input: piles = [30,11,23,4,20], h = 5
Output: 30
Example 3:

Input: piles = [30,11,23,4,20], h = 6
Output: 23
 

Constraints:

1 <= piles.length <= 104
piles.length <= h <= 109
1 <= piles[i] <= 109
'''
import math
def koko_eating_banana(piles,h) :
    mx_index = 0
    for i , val in enumerate(piles) :
        if val > piles[mx_index] :
            mx_index = i 
    l , r = 1 , piles[mx_index]
    
    eat_per_hour = 1000000007
    
    while l < r : 
        mid = (l + r ) // 2
        print(l , " " , mid , " " , r," piles : " , piles)
        ans = 0
        total_time = 0 
        for val in piles :
            ans = math.ceil(val/mid) 
            total_time += ans
        print(ans)
        if total_time <= h :
            eat_per_hour = min(eat_per_hour,mid)
            print("eat_per_hour : ", eat_per_hour)
            r = mid
        else :
            l = mid + 1

    for i in range(l , r+1 ) :
        ans , total_time = 0 , 0 
        for val in piles :
            ans = math.ceil(val/i)
            total_time += ans
        if total_time <= h :
            eat_per_hour = min(eat_per_hour , i )
    print(eat_per_hour)


piles = [30,11,23,4,20]
h = 6
#koko_eating_banana(piles,h)

def koko_eating_banana2(piles,h):

    mx_index = 0
    for i , val in enumerate(piles) :
        if val > piles[mx_index] :
            mx_index = i 
    l , r = 1 , piles[mx_index]
    
    eat_per_hour = 100000000007
    
    while l < r : 
        mid = (l + r ) // 2
        
        ans = 0
        total_time = 0 
        for val in piles :
            ans = math.ceil(val/mid) 
            total_time += ans

        if total_time <= h :
            eat_per_hour = min(eat_per_hour,mid)
        
            r = mid
        else :
            l = mid + 1

    for i in range(l , r+1 ) :
        ans , total_time = 0 , 0 
        for val in piles :
            ans = math.ceil(val/i)
            total_time += ans
        if total_time <= h :
            eat_per_hour = min(eat_per_hour , i )
    return eat_per_hour


#piles=[30,11,23,4,20]
#h=6

piles = [3,6,7,11]
h = 8
#print(koko_eating_banana2(piles,h))


'''
153. Find Minimum in Rotated Sorted Array
Medium
Topics
premium lock icon
Companies
Hint
Suppose an array of length n sorted in ascending order is rotated between 1 and n times. For example, the array nums = [0,1,2,4,5,6,7] might become:

[4,5,6,7,0,1,2] if it was rotated 4 times.
[0,1,2,4,5,6,7] if it was rotated 7 times.
Notice that rotating an array [a[0], a[1], a[2], ..., a[n-1]] 1 time results in the array [a[n-1], a[0], a[1], a[2], ..., a[n-2]].

Given the sorted rotated array nums of unique elements, return the minimum element of this array.

You must write an algorithm that runs in O(log n) time.

 

Example 1:

Input: nums = [3,4,5,1,2]
Output: 1
Explanation: The original array was [1,2,3,4,5] rotated 3 times.
Example 2:

Input: nums = [4,5,6,7,0,1,2]
Output: 0
Explanation: The original array was [0,1,2,4,5,6,7] and it was rotated 4 times.
Example 3:

Input: nums = [11,13,15,17]
Output: 11
Explanation: The original array was [11,13,15,17] and it was rotated 4 times. 


'''
def find_minimum_rotated_sorted_array(nums,l,r) :
    if l == r :
        return nums[l]
    mid = (l + r ) // 2
    if nums[mid-1] > nums[mid] and nums[mid] < nums[mid+1] :
        return nums[mid]
    a = find_minimum_rotated_sorted_array(nums,l,mid)
    b = find_minimum_rotated_sorted_array(nums,mid+1,r)
    
    
    return min(a,b)
def find_minimum_rotated_sorted_array_optimized_way(nums) :
    l,r = 0 , len(nums)-1
    while l < r :
        mid = (l + r) //2 
        if nums[mid] > nums[r] :
            l = mid + 1
        else :  
            r = mid 
    min_val = nums[l]
    for i in range(l, r+1) :
        if min_val > nums[i] :
            min_val = nums[i]
    return min_val

nums = [3,4,5,1,2]
#res = find_minimum_rotated_sorted_array(nums,0,len(nums)-1)
#print(res)


'''
33. Search in Rotated Sorted Array
Solved
Medium
Topics
premium lock icon
Companies
There is an integer array nums sorted in ascending order (with distinct values).

Prior to being passed to your function, nums is possibly left rotated at an unknown index k (1 <= k < nums.length) such that the resulting array is [nums[k], nums[k+1], ..., nums[n-1], nums[0], nums[1], ..., nums[k-1]] (0-indexed). For example, [0,1,2,4,5,6,7] might be left rotated by 3 indices and become [4,5,6,7,0,1,2].

Given the array nums after the possible rotation and an integer target, return the index of target if it is in nums, or -1 if it is not in nums.

You must write an algorithm with O(log n) runtime complexity.

 

Example 1:

Input: nums = [4,5,6,7,0,1,2], target = 0
Output: 4
Example 2:

Input: nums = [4,5,6,7,0,1,2], target = 3
Output: -1
Example 3:

Input: nums = [1], target = 0
Output: -1
 

Constraints:

1 <= nums.length <= 5000
-104 <= nums[i] <= 104
All values of nums are unique.
nums is an ascending array that is possibly rotated.
-104 <= target <= 104
'''

def find_target_rotated_sorted_array(nums,target):
    l , r = 0 , len(nums) - 1
    while l < r :
        mid = (l + r ) // 2
        if nums[mid] == target :
            return mid 
        if nums[l] < nums[mid] :
            if nums[l] <= target and target <= nums[mid] :
                r = mid 
            else :
                l = mid + 1
        else :
            if nums[mid] <= target and target <= nums[r] :
                l = mid 
            else :
                r = mid - 1
                
    for i in range(l , r+1) :
        if nums[i] == target :
            return i 
    return -1
    
nums = [4,5,6,7,0,1,2]
target = 0
#print(find_target_rotated_sorted_array(nums,target))





'''
linked list 
'''
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next


class ListNode :
    def __init__(self,val) :
        self.val = val
        self.next = None
def addTwoNumbers(l1, l2) :
    # def reverse(l1):
    #     prev = None
    #     curr = l1
    #     while curr is not None :
    #         nxt = curr.next
    #         curr.next = prev
    #         prev = curr
    #         curr = nxt
    #     return prev
    # l1 = reverse(l1)
    # l2 = reverse(l2)
    node1 = l1
    node2 = l2
    carry = 0 
    s = 0
    head = ListNode()
    node = head
    while node1 or node2 :
    
        a = node1.val if node1 else 0
        b = node2.val if node2 else 0
        s = a + b + carry
        carry = s // 10
        d = s % 10
        node.next = ListNode(d)
        node = node.next 
        if node1 : node1 = node1.next
        if node2 : node2 = node2.next
    if carry   != 0 :
        node.next = ListNode(carry)
    
    while head.next : 
        print(head.next.val)
        head = head.next
        




#addTwoNumbers(l1,l2)
#kadane's algorithm
def mx_subarray_sum(res) :
    l , r = 0 , 0
    curr = mx_sum = -10**18 #infinity
    s = 0 
    st , ed = 0,0
    while r < len(res) :
        curr = max(res[r],curr + res[r])           
        mx_sum = max(mx_sum,curr)
        r += 1
    curr = mx_sum = -10**18
    mx_st , mx_ed , st , ed= 0 , 0 ,0 , 0
    
    for i , val in enumerate(res) :
        if curr + res[i] > res[i] :
            curr = curr + res[i]
            ed = i
        else :
            curr = res[i]
            st = ed = i
        if curr > mx_sum :
            mx_sum = curr 
            mx_st = st
            mx_ed = ed
    
    print(mx_sum)
    for i in range(mx_st,mx_ed+1):
        print(res[i])
nums=[-1,1,-2,3,1,-2,-3]
#print("print max subarray sum")
#mx_subarray_sum(nums)

res = [-2,1,-3,4,-1,2,1,-5,4]
mx_subarray_sum(res)

