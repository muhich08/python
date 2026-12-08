# int - бутун сандар (мисалы: 10, -5, 10000)
# float - чыныгы сандар (мисалы: 3.14, -0.5 2.718)
# str - текст же сап (мисалы: "салам", "пайтон")

#type() -> маалымат турун аныктап берет
#id() -> дарегин коруу

x = 10
y = 5
z = x + y

print(id(x))
print(id(y))
print(id(z))

print(type(x))
print(type(y))
print(type(z))

# Kyrgyzstan, Bishkek, Jal

c = "Kyrgyzstan, Bishkek, Jal"
s = "10"

print(type(c))
print(type(s))

a = 25
b = a

print(id(a))
print(id(b))

t = 3.14
d = 200.0

print(id(t))
print(id(d))

print(type(t))
print(type(d))
