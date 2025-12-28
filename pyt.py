N = int(input("Enter the matrix size:"))
matrix = []
print("Enter the entries rowwise:")

for i in range(N):          
    a =[]
    for j in range(N):      
         a.append(int(input()))
    matrix.append(a)
  

print("Matrix is")
for i in range(N):
    for j in range(N):
        print(matrix[i][j], end = " ")
    print()


a=0
b=0

for i in range(N):
    a=a+matrix[i][i]
    b=b+matrix[i][N-1-i]

print("Sum of LD is ",a," Sum of RD is ",b)

if(a==b):
    print("Magic Matrix")
else:
    print("Not")



