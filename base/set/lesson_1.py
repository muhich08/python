# bool
# int
# str
# float
# list
# dict
# set


# a = set()
# b = {}
# C = []
# nums = {1, 2, 3, 4,1,2,3,4,1,1,1,1,1} # set
# print(nums)

nums = {1, 2, "hi", True}
print(nums)
nums.add(5)
print(nums)

people = ["asan", "uson", "asan"]
print(people) # list
print(set(people))

for i in nums: # nums = {1,2,5"hi"}
    print(i)

print(len(nums))
print(5 in nums)

nums.update({1,2,3,4,5,6,7})
print(nums)

nums.remove(7)
print(nums)
nums.discard(7)
print(nums)
nums.pop()
print(nums)