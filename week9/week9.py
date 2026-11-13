# def is_odd(n):
#     return n % 2 == 1
#
# print(is_odd(12))
# def is_leapyear(year):
#     if year % 400 == 0:
#         return True
#     elif year % 100 == 0:
#         return False
#     elif year % 4 == 0:
#         return True
#     else:
#         return False
#
# print(is_leapyear(2024))

# def print_triangular_numbers(n):
#     total = 0
#     for i in range(1, n+1):
#         total = total + i
#         print(i, total)
#
# print_triangular_numbers(5)

# def is_prime(n):
#     if n<2:
#         return False
#     for i in range(2, n):
#         if n%i == 0:
#             return False
#     return True
#
# print(is_prime(13))

# def reverse(s):
#     result = ""
#     for ch in s:
#         result = ch + result
#     return result
#
# print(reverse("hello world"))

# def remove_all_occurences(sub, s):
#     return s.replace(sub, " ")
# print(remove_all_occurences("l", "hello world"))

# def substitute(message, key):
#     alphabet = "abcçdefgğhıijklmnoöprsştuüvyz"
#     result = ""
#     for char in message:
#         index = alphabet.find(char.lower())
#         if index == -1:
#             result = result + char
#         elif char.isupper():
#             result = result + key[index].upper()
#         else:
#             result = result + key[index].lower()
#     return result
#
# key = "qtgdjeutmkolqzxcsuüomölşiqytn"
# print(substitute("Hello, World!", key))


# def remove_dups(s):
#     result = ""
#     for ch in s:
#         if ch.lower() not in result.lower():
#             result = result + ch
#     return result
#
# print(remove_dups("hello world"))