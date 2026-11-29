n=int(input("Enter number of elements:"))
arr=[]
flag=0
for i in range(n):
    element=int(input(f"Enter {i+1} element:"))
    arr.append(element)
key=int(input("Enter element to search:"))
for i in range(len(arr)):
    if key==arr[i]:
        flag=1
if flag==1:
    print("Element is present:")
else:
    print("Element NOT present")