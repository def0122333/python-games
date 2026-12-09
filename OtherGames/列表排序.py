import random

def quick_sort(nums,l,r):
    if r > l:
        q = partition(nums,l,r)
        print(q,nums[q])
        print(nums)
        quick_sort(nums,l,q-1)
        quick_sort(nums,q+1,r)

def partition(nums,l,r):
    i = random.randint(l, r)
    nums[i],nums[r] = nums[r],nums[i]
    pivot = nums[r]
    a = l
    for b in range(l,r):
        if nums[b] <= pivot:
            nums[b],nums[a] = nums[a],nums[b]
            a += 1
    nums[a], nums[r] = nums[r], nums[a]
    return a

num = [0,23,4,35,6.66,5,5,23,44,45,6,3.4,1,45,7,4,4,5,7.3,4,6,3,0,9]
quick_sort(num,0,len(num)-1)
print(num)