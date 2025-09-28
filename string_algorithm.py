# hellohello
#llohe
def is_rotation(s1,s2) :
    return len(s1) == len(s2) and s2 in (s1 + s2)

#print(f"is_rotation {is_rotation("hello","llohe") }")

#substring search (Naive O(n*m)
#hello
#llo
def naive_search(text,pattern) :
    n , m = len(text) , len(pattern)
    for i in range(n-m + 1) :
        if text[i:i+m] == pattern :
            return i 
    return -1
#print(f" naive search : {naive_search("hello","llo")}")



# kmp string matching algorithm :
# preprocessing 
def compute_longest_prefix_equal_to_suffix(s) :
    lps = [0]*len(s)
    print(len(s))
    left , right = 0 , 0
    s = list(s)
    print(s)

    while right < len(s):
        #print(f"iteration left :{left} , right: {right}")
        if right == 0 :
            right += 1
            continue
        if s[left] == s[right] :
            lps[right] = left + 1
            left += 1
            right += 1
        else :
            if left == 0 :
                lps[right] = left
                right += 1
            else :
                left = lps[left - 1]
    return lps



def kmp_string_matching(text,pattern) :
    lps = compute_longest_prefix_equal_to_suffix(pattern)
    i , j = 0 , 0
    text = list(text)
    pattern = list(pattern)
    while i < len(text) :
        if text[i]==pattern[j] :
            i += 1
            j += 1
        else :
            if j != 0 :
                j  = lps[j-1]
            else :
                i += 1
        if j == len(pattern) :
            return i - j
    return -1

    

#print(f"matching from index : {kmp_string_matching("aaaaaaaaaabcabde","abcabde")}")

'''
686. Repeated String Match
Medium
Topics
premium lock iconCompanies

Given two strings a and b, return the minimum number of times you should repeat string a so that string b is a substring of it. If it is impossible for b​​​​​​ to be a substring of a after repeating it, return -1.

Notice: string "abc" repeated 0 times is "", repeated 1 time is "abc" and repeated 2 times is "abcabc".

'''
# b maintain relative char order of a string :
def repeated_string_matching(a,b) :
    n , m = len(a) , len(b)
    repeat_no = m // n + 1
    print(f"no of repeatation {repeat_no}")
    s = a
    for i in range(repeat_no) :
        a = a + s
    idx_of_first_occurance = kmp_string_matching(a,b)
    print(f"text : {a} , pattern : {b}")
    print(f"index of first occurance {idx_of_first_occurance}")
    print(f"end index {idx_of_first_occurance + m -1}")
    minimum_repeatation =(  idx_of_first_occurance + m - 1) // n  + 1
    print(f"minimum no. of repeatation {minimum_repeatation}")
    
#repeated_string_matching("abcd","cd")



#Rabin Karp String Matching Algorithm : 
def compute_hash_value(text) :
    d = 256
    d_mul = 1
    pattern_hash_value = 0
    for i , ch in enumerate(text) :
        ch_value = ord(ch)
        #print(ch_value)
        if i == 0 :
            pattern_hash_value += ch_value
        else :
            d_mul *= d
            pattern_hash_value += d_mul * ch_value
    return pattern_hash_value
    
def Rabin_karp_string_matching(text,pattern) :
    n , m  = len(text) , len(pattern)
    d = 256
    pattern_hash_value = compute_hash_value(pattern)
    d_mul = 1
    d_left = 1
    current_hash_value = 0
    for i  in range(m) :
        ch_value = ord(text[i])
        #print(ch_value)
        if i == 0 :
            current_hash_value += ch_value
        else :
            d_mul *= d
            current_hash_value += d_mul * ch_value
    if current_hash_value == pattern_hash_value :
        return len(pattern) - 1
    for i in range(len(pattern),len(text)) :
        ch_value = ord(text[i])
        d_mul *= d
        current_hash_value += (d_mul * ch_value ) - (ord(text[i-m]) * d_left)
        d_left *= d
        if current_hash_value == pattern_hash_value :
            return i
    return -1 

        
    
    #print(current_hash_value)
        
        
        
        
#last_index = Rabin_karp_string_matching("aaaaaaaaa","aaaa")
#print(last_index)
 




#palindrom checking :
''' 
abccba

'''
def is_palindrom(s) :
    left , right = 0,len(s) -1
    while left < right :
        if s[left] != s[right] :
            return False
        left += 1
        right -= 1
    return True

print(is_palindrom("abcba"))
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
        
        
        
        
        
        
