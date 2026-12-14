####################linear search #######################
nums=[2,5,4,3,7,8]
target=9
nums.sort()
for i in range(len(nums)):
    if nums[i]==target:
        print("target=",target,"found at index=",i)
        break
else:
    print("-1") 

#############binary_search##############
high=len(nums)-1
low=0
for i in range(low,high):
    mid=(low+high)//2
    if nums[mid]==target:
        print("target=",target,"found at index=",mid)
        break
    elif nums[mid]<target:
        low=mid+1
    else:
        high=mid-1


#14/12/2026
#write a program to find first and last occurance of an element in a sorted array
nums=[1,2,3,4,5,5,5,6,7]
target=5
low=0
result=[]
high=len(nums)-1
#first occurrence
while low<=high:
    mid=(low+high)//2
    if nums[mid]==target:
        high=mid-1
    elif nums[mid]<target:
        low=mid+1
    else:
        high=mid-1
result.append(low)
#last occurrence
low=0
high=len(nums)-1
while low<=high:
    mid=(low+high)//2
    if nums[mid]==target:
        low=mid+1
    elif nums[mid]<target:
        low=mid+1
    else:
        high=mid-1
result.append(high)
print(result)



#find the insert position of the target element
nums=[1,3,5,6]
target=4
low=0
high=len(nums)-1
while low<=high:
    mid=(low+high)//2
    if nums[mid]==target:
        print("target=",target,"found at index=",mid)
        break
    elif nums[mid]<target:
        low=mid+1
    else:
        high=mid-1
print("insert position of target=",target,"is at index=",low)






