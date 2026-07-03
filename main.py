import math

def gcd(a, b):
    """Наибольший общий делитель"""
    while b:
        a, b = b, a % b
    return a

def is_prime(n):
    """Проверка, простое ли число"""
    if n < 2:
        return False
    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0:
            return False
    return True

def find_possible_e(phi):
    """Все возможные e: простые, взаимно простые с phi, меньше phi"""
    e_list = []
    for e in range(2, phi):
        if is_prime(e) and gcd(e, phi) == 1:
            e_list.append(e)
    return e_list

def mod_inverse(e, phi, count=5):
    """Находит count значений d, таких что d*e ≡ 1 mod phi"""
    d_values = []
    d = 1
    while len(d_values) < count:
        if (e * d) % phi == 1:
            d_values.append(d)
        d += 1
    return d_values


# ==================== RSA ====================
def rsa():
    print("=" * 50)
    print("АЛГОРИТМ RSA")
    print("=" * 50)

    p = int(input("Введите простое число p: "))
    q = int(input("Введите простое число q: "))

    n = p * q
    phi = (p - 1) * (q - 1)

    print(f"\n--- Промежуточные результаты ---")
    print(f"n = p * q = {p} * {q} = {n}")
    print(f"φ(n) = (p-1)*(q-1) = ({p}-1)*({q}-1) = {phi}")

    e_all = find_possible_e(phi)
    print(f"\nВсего возможных значений e: {len(e_all)}")
    print(f"Список e: {e_all}")

    e = int(input(f"\nВыберите e из списка выше: "))
    while e not in e_all:
        e = int(input(f"Ошибка! e должно быть из списка. Выберите e: "))

    d_values = mod_inverse(e, phi, 5)
    print(f"\n--- 5 значений d для e = {e} ---")
    for i, d in enumerate(d_values, 1):
        print(f"d{i} = {d}  (проверка: {e} * {d} mod {phi} = {(e * d) % phi})")

    d = d_values[0]
    print(f"\n--- Ключи ---")
    print(f"Открытый ключ: {{e, n}} = {{{e}, {n}}}")
    print(f"Закрытый ключ: {{d, n}} = {{{d}, {n}}}")

    print(f"\n--- Проверка шифрованием ---")
    M = int(input("Введите сообщение для шифрования (число M < n): "))
    while M >= n:
        M = int(input(f"Ошибка! M должно быть меньше {n}. Введите M: "))

    C = pow(M, e, n)
    M_dec = pow(C, d, n)

    print(f"Шифрование:  C = M^e mod n = {M}^{e} mod {n} = {C}")
    print(f"Дешифрование: M = C^d mod n = {C}^{d} mod {n} = {M_dec}")
    print(f"Совпадает: {M == M_dec}")


# ==================== ДИФФИ-ХЕЛЛМАН ====================
def diffie_hellman():
    print("\n" + "=" * 50)
    print("ПРОТОКОЛ ДИФФИ-ХЕЛЛМАНА")
    print("=" * 50)

    g = int(input("Введите g (общее основание): "))
    p = int(input("Введите p (общий модуль): "))
    a = int(input("Введите a (секретное число Алисы): "))
    b = int(input("Введите b (секретное число Боба): "))

    print(f"\n--- Промежуточные результаты ---")
    A = pow(g, a, p)
    B = pow(g, b, p)
    print(f"Алиса вычисляет: A = g^a mod p = {g}^{a} mod {p} = {A}")
    print(f"Боб вычисляет:    B = g^b mod p = {g}^{b} mod {p} = {B}")

    print(f"\n--- Обмен ключами ---")
    Ka = pow(B, a, p)
    Kb = pow(A, b, p)
    print(f"Алиса вычисляет: Ka = B^a mod p = {B}^{a} mod {p} = {Ka}")
    print(f"Боб вычисляет:    Kb = A^b mod p = {A}^{b} mod {p} = {Kb}")

    print(f"\n--- Итог ---")
    print(f"Общий секретный ключ K = {Ka}")
    print(f"Ключи совпадают: {Ka == Kb}")


# ==================== ГЛАВНОЕ МЕНЮ ====================
def main():
    while True:
        print("\n" + "=" * 50)
        print("КРИПТОГРАФИЧЕСКИЕ АЛГОРИТМЫ")
        print("=" * 50)
        print("1. Алгоритм RSA")
        print("2. Протокол Диффи-Хеллмана")
        print("3. Выход")
        choice = input("Выберите пункт (1-3): ")

        if choice == "1":
            rsa()
        elif choice == "2":
            diffie_hellman()
        elif choice == "3":
            print("Программа завершена.")
            break
        else:
            print("Неверный выбор, попробуйте снова.")


if __name__ == "__main__":
    main()