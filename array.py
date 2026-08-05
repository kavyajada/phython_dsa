
#     prefix=[arr[0]]
#     for i in range(1,len(arr)):
#         prefix.append(prefix[i-1]+arr[i])
#     return prefix

 

# arr=[2,5,8,12,16,23,38,45,56,72]
# print(arr[5])


# arr=[2,5,8,12,16,23,38,45,56,72]
# target=23
# for i in range(len(arr)):
#     if arr[i]==target:
#         print(i)
#         break


# arr=[2,5,8,12,16,23,38,45,56,72]
# low=0
# high=len(arr)-1
# target=23
# while low<=high:
#     mid=low+high//2
#     if arr[mid]==target:
#         print(mid)
#         break
#     elif arr[mid]<ta


# arr=[3,4,2,1,5,8,7]
# def merge_sort(arr):
#     if len(arr)>1:
#         mid = len(arr)//2
#         left = arr[:mid]
#         right = arr[mid:]
#         merge_sort(left)
#         merge_sort(right)
#         lp=0
#         rp=0
#         fp=0
#         while lp<len(left) and rp<len(right):
#             if left[lp]<right[rp]:
#                 arr[fp]=left[lp]
#                 lp+=1
#             else:
#                 arr[fp]=right[rp]
#                 rp+=1
#             fp+=1
#         while lp<len(left):
#             arr[fp]=left[lp]
#             lp+=1
#             fp+=1
#         while rp<len(right):
#             arr[fp]=right[rp]
#             rp+=1
#             fp+=1
# print("Before sorting:",arr)
# merge_sort(arr)
# print("After sorting:",merge_sort(arr))


























