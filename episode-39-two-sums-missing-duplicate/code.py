def find_duplicate_and_missing(numbers):
    n = len(numbers)
    delta = sum(numbers) - n * (n + 1) // 2
    squares = sum(x*x for x in numbers) - n*(n+1)*(2*n+1)//6
    duplicate = (squares // delta + delta) // 2
    return duplicate, duplicate - delta

print(find_duplicate_and_missing([1, 2, 2, 4, 5]))
