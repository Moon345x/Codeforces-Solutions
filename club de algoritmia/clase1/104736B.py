from collections import Counter
def posible(nums):
    freq = Counter(nums)
    for x in freq:
        if freq[x] % 3 != 0:
            return "Y"
    return "N" 
n = int(input())
nums = list(map(int, input().split()))
print(posible(nums))