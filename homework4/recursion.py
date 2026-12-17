def flatten(items):
    result=[]
    for item in items:
        if isinstance(item, list):
            result.extend(flatten(item))
        else:
            result.append(item)
    return result

def factorial(n):
    if not isinstance(n,int) or isinstance(n, bool):
        raise TypeError("n must be an integer")
    if n<0:
        raise ValueError("n must be non-negative")
    if n<=1:
        return 1
    return n*factorial(n-1)

def fib(n, cache=None):
    if cache is None:
        cache={}
    if n in cache:
        return cache[n]
    if n==0:
        return 0
    if n==1:
        return 1

    cache[n]=fib(n-1,cache)+fib(n-2,cache)
    return cache[n]


if __name__ == "__main__":
    print(f"flatten: {flatten([1, [2, [3, [4]]]])}")
    print(f"factorial(5): {factorial(5)}")              
    print(f"fib(10): {fib(10)}")

