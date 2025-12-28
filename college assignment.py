def reverse_list(a):
    for i in range(len(a)-1,-1,-1):
        print(a[i],end=" ")
    

x = [7,3,4,8,9,2,3]
print("Original list:", x)
print("Reversed list: ",end="")
reverse_list(x)
