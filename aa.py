# a = [10, 5, 8, 20, 15]
# num1 = a[0]
# num2 = a[0]

# for x in a:
#     if x > num2:
#         num2 = num1
#         num1 = x
#     elif x > num2 and x != num1:
#         num2 = x

# print(num2)  



# nums = [1, 2, 2, 3, 4, 4, 5]
# unique = []
# for n in nums:
#     if n not in unique:
#         unique.append(n)

# print(unique)  



# c = "apple"
# result = {}

# for ch in c:
#     if ch in result:
#         result[ch] += 1
#     else:
#         result[ch] = 1
# print(result) 



# arr = [5, 10, 15, 20]
# k = 2 
# print(arr[k])




# def is_even(n):
#     return n % 2 == 0
# print(is_even(4))
# print(is_even(7))


# num = [1, 2, 3, 4]
# print(num[-1])



arr = [1,4,6,8]
x = 6
a = False
for num in arr:
    if num == x:
        a = True
        print(a)


arr = [1, 3, 1, 5, 1]
x = 1
count = 0
for num in arr:
    if num == x:
        count += 1
print(count)

 
arr = [7, 3, 5, 1, 9]
minimum = arr[0]
for num in arr:
    if num < minimum:
        minimum = num
        print(minimum)


s = 'level'
is_palindrome = True
for i in range(len(s) // 2):
    if s[i] !=  s[-i -1]:
        is_palindrome = False
        break
    print(is_palindrome)






 