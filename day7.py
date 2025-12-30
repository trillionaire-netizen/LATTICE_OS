'''Recursion day 7'''
# Day 7: Recursion - The Fibonacci Trace
# This program visualizes how a recursive function "dives" deep and "surfaces" back up.

def fib_visual(n, depth=0):
    indent = "  " * depth  # Create visual spacing based on depth
    print(f"{indent}⬇️ Calling fib({n})")

    # 1. Base Case: When to stop
    if n <= 1:
        print(f"{indent}✅ Base case reached: returning {n}")
        return n

    # 2. Recursive Step: The split
    # We calculate (n-1) first, then (n-2)
    left = fib_visual(n - 1, depth + 1)
    right = fib_visual(n - 2, depth + 1)
    
    result = left + right
    print(f"{indent}⬆️ Returning fib({n}) = {result} ({left} + {right})")
    return result


def factorial(n):
    print(f'calling factorial of {n}')
    if n<=1:
        return n
    res =  n*factorial(n-1)
    print(f'res of factorial {n} is {res}')
    return res
def sum_of_digits(n):
    print(f'calling sum of digits of {n}')
    if n%10==n:#456
        return n
    res = sum_of_digits(n//10) + sum_of_digits(n%10)
    print(f'The result of this was {res}')
    return res

def reverse_string(s):
    print(f'calling the reverse of {s}')
    if len(s)<=1:
        return s
    res = reverse_string(s[1:])+s[0]
    print(f'the reverse of {s} is {res}')
    return res

def palindrome(s):
    if len(s)<=1:
        return True
    l = (s[0])
    r = s[-1]
    if  l != r:
        return False
    return palindrome(s[1:-1])
    #in order to make sure capital and lowercase letters are not differentiated we have to make the raw input to clean input

def staircase(n):
    #assume w have to climb a stair case and we can only take 2 or 1 step at a time
    #what would be the maximum possible ways to reach the nth stair 
    print(f'Solving for stair {n}')
    if n==1: return 1
    if n==2 :return 2
    #remember permutation mattters
    res = staircase(n-1) + staircase(n-2)
    return res

    #if n = 100 it will calculate the climb(3) 200 trillion times 
    #to optimize that we will use the concept of MEMOIZATION
memo = {}
def staircase2(n):#memoization
    print(f'Calling staircase2 for {n}')
    if n in memo:
        return memo[n]
    if n==1: return 1
    if n==2: return 2

    res = staircase2(n-2) + staircase2(n-1)
    memo[n] = res
    return res

if __name__ == '__main__':
    #print(staircase(50)) too much time 20 billion operations
    print(staircase2(50)) 
