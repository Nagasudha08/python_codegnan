#linear search
# def linear_search(arr, target):
#     for i in range(len(arr)):
#         if arr[i]==target:
#             return i
#     return -1
# arr=[10,50,20,30]
# target=20
# result=linear_search(arr, target)
# print("Element found at index: ", result)

#binary search
# def binary_search(arr, target):
#     left=0
#     right=len(arr)-1
#     while left<=right:
#         mid=(left+right)//2
#         if arr[mid]==target:
#             return mid
#         elif arr[mid]<target:
#             left=mid+1
#         else:
#             right=mid-1
#     return -1
# arr=[10,20,30,40,50]
# target=30
# result=binary_search(arr, target)
# if result !=-1:
#     print("element found at index: ", result)
# else:
#     print("element not found")

#bubble sort
# def bubble_sort(arr):
#     n=len(arr)
#     for i in range(n):
#         for j in range(0, n-i-1):
#             if arr[j]>arr[j+1]:
#                 arr[j], arr[j+1]=arr[j+1], arr[j]
#     return arr
# arr=[5,2,4,1]
# print(bubble_sort(arr))

#selection sort
# def selection_sort(arr):
#     n=len(arr)
#     for i in range(n):
#         min_index=i
#         for j in range(i+1, n):
#             if arr[j]<arr[min_index]:
#                 min_index=j
#         arr[i], arr[min_index]=arr[min_index], arr[i]
#     return arr
# arr=[5,1,2,4]
# print(selection_sort(arr))

#insertion sort
# def insertion_sort(arr):
#     n=len(arr)
#     for i in range(1, n):
#         key=arr[i]
#         j=i-1
#         while j>=0 and arr[j]>key:
#             arr[j+1]=arr[j]
#             j-=1
#         arr[j+1]=key
#     return arr
# arr=[5,2,4,1]
# print(insertion_sort(arr))

#merge sort
# def merge_sort(arr):
#     if len(arr)<=1:
#         return arr
#     #divide arr by two parts
#     mid=len(arr)//2
#     left=arr[:mid]
#     right=arr[mid:]
#     #recrusively sort arrays
#     left=merge_sort(left)
#     right=merge_sort(right)
#     #merge to halves
#     return merge(left,right)
#this method is mainly for comparison of values
# def merge(left, right):
#     result=[]
#     i=0
#     j=0
#     #compare elements from both arrays
#     while i<len(left) and j<len(right):
#         if left[i]<right[j]:
#             result.append(left[i])
#             i+=1
#         else:
# result.append(right[j])


#quick sort
def quick_sort(arr):
    if len(arr)<=1:
        return arr
    n=len(arr)
    index=n//2
    pivot=arr[index]
    left=[x for x in arr if x<pivot]
    middle=[x for x in arr if x==pivot]
    right=[x for x in arr if x>pivot]
    return quick_sort(left)+middle+quick_sort(right)
arr=[10,7,1,5]
print(quick_sort(arr))


#linkedlist

class Node:
    def __init__(self, data):
        self.data=data
        self.next=None

class Linkedlist:
    def __init__(self):
        self.head=None

    def insert_at_beginning(self,data):
        new_node=Node(data)
        #ll is empty
        if self.head is None:
            self.head=new_node
        #ll is not empty
        new_node.next=self.head
        self.head=new_node

    def insert_at_ending(self,data):
        new_Node=Node(data)
        #ll is empty
        if self.head is None:
            self.head=new_Node
        #ll is not empty
        current=self.head
        while current.next is not None:
            current=current.next
            current.next=new_Node

    def insert_at_position(self, position, data):
        if position<0:
            print("invalid")
        if position==0:
            self.insert_at_beginning(data)
        #if position has more than 1
        new_node=Node(data)
        current=self.head
        for _ in range(position-1):
            current=self.head
        new_node.next=current.next
        current.next=new_node
        
    def delete_at_beginning(self):
        #ll is empty
        if self.head is None:
            print("Linked list empty")
        #ll has only one element
        if self.head.next is None:
            self.head=None
            return
        #ll has more than one element
        self.head=self.head.next

    def delete_at_ending(self):
        #ll has more than one element
        current=self.head
        while current.next.next is not None:
            current=current.next
        current.next=None


    