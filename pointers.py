# arr = [1,2,3,3,5,6,7,8]
# target = 15
# left = 0
# right = len(arr)-1
# while left<right:
#     if arr[left]+arr[right]==target:
#         print(left,right)
#         break
#     elif arr[left]+arr[right]<target:
#         left+=1
#     else:
#         right-=1
# else:
#     print("No pair found")

# x=input("enter a string:")
# left=0
# right=-len(x)-1
# while left<right:
#     if x[left]!=x[right]:
#         print("not a palindrome")
#         break
#     left+=1
#     right-=1
# else:
#     print("palindrome")
nums=[2,3,1,2,4,3]
target=7
def min_subarray_len(nums,target):
    left=0
    right=0
    sum_sum=0
    min_len=float('inf')
    while right<len(nums):
        sub_sum+=nums[right]
        while sub_sum>=target:
            min_len=min(min_len,right-left+1)
            sum_sum=[left]
            left+=1
        right+=1
    return min_len if min_len!=float('inf') else 0
