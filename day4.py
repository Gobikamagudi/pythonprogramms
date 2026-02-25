'''def anagram(s1, s2):
    return sorted(s1) == sorted(s2)
def anagram2(s1, s2):
    return sorted(s1.replace(" ", "").lower()) == sorted(s2.replace(" ", "").lower())
print(anagram("listen", "silent"))
print(anagram2("hello", "hai"))'''

#FIZZBUZZ
'''for i in range(1, 101):
    if i % 15 == 0:
        print("FizzBuzz")
    elif i % 3 == 0:
        print("Fizz")
    elif i % 5 == 0:
        print("Buzz")
    else:
        print(i)'''

#MAJORITY ELEMENT
'''def majority_element(nums):
    count = 0
    candidate = None
    for num in nums:
        if count == 0:
            candidate = num
        count += (1 if num == candidate else -1)
    return candidate'''
#INTERSECTON OF TWO ARRAYS
'''def intersection(nums1, nums2):
    set1 = set(nums1)
    set2 = set(nums2)
    return list(set1 & set2)
nums1 = [1, 2, 2, 1]
nums2 = [2, 2]
print(intersection(nums1, nums2))'''

#UNION OF TWO ARRAYS
'''def union(nums1, nums2):
    set1 = set(nums1)
    set2 = set(nums2)
    return list(set1 | set2)'''

#REVERSE STRING
