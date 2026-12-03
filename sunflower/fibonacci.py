import sys
import typing

def fibonacci(rank):
    if not isinstance(rank, int):
        raise ValueError("rank must be an integer")
    rank = int(rank)
    #if not rank in range(6):
    #    raise ValueError("fibonacci only works for positive values up to 5")

    #values = [0, 1, 1, 2, 3, 5]

    fib1 = 0
    fib2 = 1
    total = 0
    i = 0
    if rank == 0:
        return 0
    if rank == 1:
        return 1
    else:
        while i < rank - 1:
            total = fib1 + fib2
            fib1 = fib2
            fib2 = total
            i += 1
    
    return total
