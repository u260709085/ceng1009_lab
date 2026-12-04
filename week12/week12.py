# def combine_lists(list1, list2):
#     combined = list1 + list2
#     print(combined)
# combine_lists([1, 2, 3, 4], ["Red", "Green", "Black"])

# def print_common_elements(list1, list2):
#     for element in list1:
#         if element in list2:
#             print(element)
#
# a = [1, 2 ,3 ,4 ,5]
# b = [4, 5, 6, 7, 8, 9]
# print_common_elements(a, b)

# def check_palindrome(a_list):
#     reversed_list = []
#     for element in a_list:
#         reversed_list.insert(0, element)
#     if a_list == reversed_list:
#         print("Palindrome")
#     else:
#         print("Not Palindrome")
#
# a = [1, 2, 3, 2, 1]
# b = [4, 5 ,6]
# check_palindrome(a)
# check_palindrome(b)

# def second_largest(arr):
#     largest = max(arr)
#     second = None
#     for element in arr:
#         if element != largest:
#             if second == None or element > second:
#                 second = element
#     return second
#
# a = [10, 3, 8, 10, 2]
# print(second_largest(a))

# def filter_range(a_lst):
#     result = []
#     for i in a_lst:
#         if 10 <= i <= 50:
#             result.append(i)
#     return result
#
# a = [5, 10, 25, 50, 51, 33, 8]
# print(filter_range(a))

# def interleaveString(string1, string2):
#     result = ""
#     for i in range(len(string1)):
#         result += string1[i] + string2[i]
#     return result
# print(interleaveString("abcd", "efgh"))

# def factorial(n):
#     result = 1
#     for i in range(1, n+1):
#         result *= i
#     return result
#
# def isStrong(n):
#     total = 0
#     for digit in str(n):
#         total = total + factorial(int(digit))
#     return total == n
#
# print(isStrong(145))

# passed = 0
# failed = 0
# total = 0
# count = 0
#
# score = int(input("Enter score: "))
# while score != -1:
#     if score >= 60:
#         passed = passed + 1
#     else:
#         failed = failed + 1
#     total = total + score
#     count = count + 1
#     score = int(input("Enter score: "))
#
# print("Passed: ", passed)
# print("Failed: ", failed)
# if count == 0:
#     print("No scores entered")
# else:
#     print("Average:", total/count)

