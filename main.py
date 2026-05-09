# Integer interning haqida ma'lumot
interned = {}

def integer_interning(n):
    global interned
    if n in interned:
        return interned[n]
    else:
        interned[n] = n
        return n

# Misol uchun sonlarni interning qilish
print(integer_interning(10))  # 10
print(integer_interning(10))  # 10 (interned da mavjud)
print(integer_interning(-5))  # -5
print(integer_interning(0))   # 0
print(integer_interning(1))   # 1
print(integer_interning(2))   # 2
print(integer_interning(3))   # 3
print(integer_interning(4))   # 4
print(integer_interning(5))   # 5
print(integer_interning(6))   # 6
print(integer_interning(7))   # 7
print(integer_interning(8))   # 8
print(integer_interning(9))   # 9
