'''
Backtracking Template :
def backtrack(path,choices) :
    if path is a valid solution :
        save path
        return
    
    for choice in choices :
        if choice is valid :
            path.append(choice)
            backtrack(path,choices)
            path.pop()
            
'''


''' 
Generate All subsets (power set)
'''


def subsets(nums) :
    res = []
    def backtrack(start,path) :
        new_list = []
        for v in path :
            new_list.append(v)
        res.append(new_list)  # record current subset
        #res.append(path[:]) # create a new list object of the current elements in path other wise when we pop from path then pop also from result.
        for i in range(start,len(nums)) :
            path.append(nums[i])
            backtrack(i+1,path)
            path.pop()
    backtrack(0,[])
    print(res)

#nums = [1,2,3,4]
#subsets(nums)


'''
Generate all permutations :
'''
def permutations(nums) :
    res = []
    used = [False]*len(nums)
    
    def backtrack(path) :
        if len(path) == len(nums) :
            res.append(path[:])
            return
        for i in range(len(nums)) :
            if not used[i] :
                used[i] = True
                path.append(nums[i])
                backtrack(path)
                path.pop()
                used[i] = False # undo
    backtrack([])
    print(res)

nums = [1,2,3,4]
#permutations(nums)


def solveNQueens(n):
    res = []                                 # collects all valid board configurations
    board = [["."] * n for _ in range(n)]    # n×n board, '.' means empty

    cols = set()                             # columns already containing a queen
    diag1 = set()                            # main diagonals (r - c)
    diag2 = set()                            # anti-diagonals (r + c)

    def backtrack(r):
        if r == n:                           # placed queens in all rows → found a solution
            res.append(["".join(row) for row in board])
            return

        for c in range(n):                   # try to place a queen in row r, column c
            if c in cols or (r - c) in diag1 or (r + c) in diag2:
                continue                     # conflict → skip this column

            # --- choose ---
            board[r][c] = "Q"                # place queen
            cols.add(c)                      # mark column as used
            diag1.add(r - c)                 # mark main diagonal as used
            diag2.add(r + c)                 # mark anti-diagonal as used

            # --- explore ---
            backtrack(r + 1)                 # move to next row

            # --- unchoose (backtrack) ---
            board[r][c] = "."                # remove queen
            cols.remove(c)                   # free column
            diag1.remove(r - c)              # free main diagonal
            diag2.remove(r + c)              # free anti-diagonal

    backtrack(0)                             # start placing from row 0
    for item in res :
        print("n queen solution ")
        for ch in item :
            print( ch)
    return res
#solveNQueens(4)



def remove_indices(str1,str2) :
    mismatch_indices = []
    
    j = 0 
    for i in range(len(str1)) : 
        if str1[i] == str2[j] :
            if j == len(str2)-1 :
                continue
            j += 1
        else :
            mismatch_indices.append(i)
    if len(mismatch_indices) == 1 :
        ans = []
        k = mismatch_indices[0]
        ans.append(k)
        while k > 0 :
            if str1[k] == str1[k-1] :
                ans.append(k-1)
                k-= 1
            else :
                break
        k = mismatch_indices[0]
        while k < len(str1)-1 :
            if str1[k] == str1[k+1] :
                ans.append(k+1)
                k+=1
            else :
                break
        ans.sort()
        return ans
    elif len(mismatch_indices) > 1 :
        return [-1]
    else :
        ans = []
        k = len(str1) - 1
        ans.append(k)
        while k > 0 :
            if str1[k] == str1[k-1] :
                ans.append(k-1)
                k -= 1
            else :
                break
        ans.sort()
        return ans
        
        
a = "abbc"
b = "abc"
#a = "baaac"
#b = "baac"
#print(f"remove indices to make equal : {remove_indices(a,b)}")

    
