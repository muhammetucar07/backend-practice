# Veri tipleri
numbers = [1, 2, 3, 4, 5]
odd_numbers = [n for n in numbers if n % 2 != 0]
print("Tek sayılar:", odd_numbers)

# Fonksiyonlar
def greet(name, age=None):
    if age:
        return f"Merhaba {name}, {age} yaşındasın."
    return f"Merhaba {name}!"
print(greet("Ali"))
print(greet("Veli", 30))

# Hata yönetimi
try:
    result = 10 / 0
except ZeroDivisionError:
    print("Sıfıra bölme hatası!")

# Context manager
with open("example.txt", "w") as f:
    f.write("Merhaba Dünya\n")
