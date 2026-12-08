# input менен генератор списковту колдонуу
# 4 5 6 7 8 9
from shlex import split

#nums = input("ведите число через пробел: "). split()


# summ = 0
# for num in nums:
#     summ += int(num)
#
# print(summ)

nums = [int(num) for num in input("ведите число через пробел: ").split()]
print(nums)