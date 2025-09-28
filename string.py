s = "hello alice"
print(s.upper()) # print HELLO ALICE

def reverse_string(str):
    return str[::-1]
    

def print_string_character(str):
    for c in str:
        print(c) 
        
        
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



    
    
    
    
    
    
    
    
    
            
            
#print_string_character("bob")        

#print(f"reversed string {reverse_string("alice")}")

#print("rinky" in "sachiv ji love pinky")

text = "ababababababcdab"
pattern = "abababcd"
#print(f"text : {text}")
#print(f"kmp_pattern matching")
#pattern_matching_kmp(text,pattern)

txt = "abacdaef"
longest_substring_without_repeating(txt)

optimized_longest_substring_without_repeating(txt)
