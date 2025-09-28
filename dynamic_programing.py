def fibonacci(n) :
    if n == 0 or n == 1 :
        return n 
    return fibonacci(n-1) + fibonacci(n-2)


#bottom up tabulation method 
def fib_with_memoization_bottom_up(n) :
    fib = [0,1]
    if n == 0 or n == 1 :
        return n
    for i in range(2 , n + 1) :
        fib.append(fib[i-1] + fib[i-2])
    print(fib)
    return fib[n]
   
# top down memoization 
def fib_with_memoization_top_down(n) :
    memo = [-1] * 10009
    def top_down(n) :
        if memo[n] != -1 :
            return memo[n]
        if n == 0 or n == 1 :
            memo[n] = n 
            return n
            
        memo[n] = top_down(n-1) + top_down(n-2)
        return memo[n]
    return top_down(n)
            
#print(f"fibonacci : {fibonacci(100) }")

#print(f" with memoization : {fib_with_memoization_bottom_up(100)}")

print(f" memoization with top down  : {fib_with_memoization_top_down(100)}")
