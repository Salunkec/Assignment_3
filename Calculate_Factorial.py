def factorial(num):
    if num < 0:
        return "Negative numbers are not allowed"
    result = 1
    for i in range(1 ,num+1):
        result *= i
    return result
num_1 = int(input("Enter a number: "))
print(f"Factorial of {num_1} is : {factorial(num_1)}")





