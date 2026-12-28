"""Exp 2: Arithmetic, factorial and Fibonacci."""
def factorial(n):
    if n < 0: raise ValueError("n must be non-negative")
    return 1 if n <= 1 else n * factorial(n - 1)
def fibonacci(n):
    if n < 0: raise ValueError("n must be non-negative")
    if n == 0: return []
    seq = [0, 1]
    while len(seq) < n: seq.append(seq[-1] + seq[-2])
    return seq[:n]
if __name__ == "__main__":
    a, b = 12, 4
    print("Addition:", a+b, "Subtraction:", a-b, "Multiplication:", a*b, "Division:", a/b)
    print("Factorial of 5:", factorial(5))
    print("First 10 Fibonacci numbers:", fibonacci(10))
