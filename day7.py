'''#target add example1
nums = [1,4,5,3,6]
target = 11
res = "-1"
flag = False
for i in range(len(nums)-1):
    for j in range(i+1,len(nums)):
        if nums[i]+nums[j] == target:
            res = nums[i],nums[j]
            break
print(res)

#method-2
nums = [1,6,4,5,3]
target = 7
unique = set()
for i in nums:
    required = target - i 
    if required in unique:
        print(i,required)
    unique.add(i)

#missing number
nums = [1,2,4,5,6]
for i in range(len(nums)-1):
    if nums[i]+1 != nums[i+1]:
        print(nums[i]+1)
        break

#method-2
n = 5
nums = [1,2,4,5]
sum1 = n*(n+1)//2
sum2 = sum(nums)
print(sum1-sum2)'''

#

