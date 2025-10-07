# def is_even(num):
#     if num % 2 == 0:
#      return True

#     else:
#         return False

# print(is_even(10))


def sum_list(numbers):
    total = 0
    for n in numbers:
        total += n
    return total

print(sum_list([1, 2, 3, 4]))