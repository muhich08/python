# bool -> логикалык маалымат туру (логический тип)

# true - чын
# false - жалган

# <    кичине
# >    чон
# <=   кичине же барабар
# >=   чон же барабар
# ==   барабар
# !=   барабар эмес

a = 5
b = 12 % 3
c = 2 ** 2

result = a > b + c # true
#      = 5 > 0 + 4 -> 5 > 4
print(result)


number = int(input("бир сан жаз: "))

# 1.3.5.7.9
# 2.4.6.8.10

res = number % 2 == 1
#       3    % 2 == 1 -> 1 == 1
print(res)

# and -> жана -> *
# or -> же -> +
# not -> эмес

# true = 1
# false = 0

res = 5 > 4 and 3 < 2
# res = true and false
# res = 1 * 0 = 0

print(res)

res = 5 > 4 or 3 < 2
# res =true or false
# res =1 + 0 = 1
print(res)


a = 20
b = 20.5
c = "paython"

print(bool(a))
print(bool(b))
print(bool(c))

# "", 0, 0.0