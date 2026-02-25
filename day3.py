'''def fib(n):
    if n<=1:
        return n
    else:
        return (fib(n-1)+fib(n-2))
n=int(input("Enter the number of terms:"))
if n<=0:
    print("Please enter a positive integer")
else:    
    print("Fibonacci sequence:")
    for i in range(n):
        print(fib(i))'''

'''class Solution:
    def fib(self, n):
        if n <= 1:
            return n

        a, b = 0, 1
        for _ in range(2, n + 1):
            a, b = b, a + b

        return b
n = int(input("Enter the number of terms: "))'''

'''#LIST
a = [1,2,3,4,5]
b = [6,7,8,9,10]
c=b.copy()
a.index(3) 
a.append(6)
a.insert(2, 10)
a.remove(4)
b.clear()
print(c.count(6))
print(a[1:4])
print(a[::2])
print(a[0])
print(20  in a)
print(2 in a)
print(a)
print(a+b)
a.pop()
print(a)'''
#LAMBDA FUNCTION
'''numbers = [1, 2, 3, 4, 5]
squares = list(map(lambda x: x * x, numbers))
print(squares)'''

#MAP - Iterate  #FILTER - Condition
 
'''numbers = [1, 2, 3, 4, 5]
squares = list(filter(lambda x: x * x, numbers))
print(squares)'''

'''a=[1,2,3,4,5,6,7,8,9,10]

even_numbers = list(filter(lambda x: x % 2 == 0, a))
odd_numbers = list(filter(lambda x: x % 2!= 0, a))
print("Even numbers:", even_numbers)
print("Even count:", len(even_numbers))
print("Odd numbers:", odd_numbers)
print("Odd count:", len(odd_numbers))'''

#PALINDROM USING SLICING
'''x = int(input("Enter a number: "))
s = str(x)
if s == s[::-1]:
    print("Palindrome")
else:
    print("Not Palindrome")'''
    
#PALINDROM WITHOUT SLICING
'''x = int(input("Enter a number: "))
s = str(x)
rev = ""
for ch in s:
    rev = ch + rev 
if s == rev:
    print("Palindrome")
else:
    print("Not Palindrome")'''

    #WORD PALINDROM
word = input("Enter a word: ")
rev = ""
for ch in word:
    rev = ch + rev  
if word == rev:
    print("Palindrome")
else:
    print("Not Palindrome")


