# DC ==> DIVIDE AND CONQUER

# TIME COMPLEXITY IS VERY LESS
# SPACE COMPLEXITY REUSABILITY OF SAME FUNCTION OR SEGREGATING INTO FINITE FUNCTIONS
# follow notes





# write a code to print 2-D matrix in a SPIRAL PATTERN using DIVIDE-CONQUER APPROACH in a CLOCK-WISE DIRECTION
#  write a code to TRAVERSE 2-D matrix in a SPIRAL PATTERN using DIVIDE-CONQUER APPROACH in a CLOCK-WISE DIRECTION and print the VISITED PATH
# write a code to print DIAGNOL 
# write a code to print ANTI-DIAGNOL
# write a code to print all DIAGNOL ELEMENTS


# write a code to print 2-D matrix in a SPIRAL PATTERN 
# using DIVIDE-CONQUER APPROACH in a CLOCK-WISE DIRECTION

'''n=int(input("Enter the Size:"))
matrix=[[0]*n for _ in range(n)]
print(matrix)
num=1
top=left=0
bottom=right=n-1
while left<=right and top<=bottom:
    for i in range(left,right+1): # top
        matrix[top][i]=num
        num+=1
    top+=1
    for i in range(top,bottom+1): # right
        matrix[i][right]=num
        num+=1
    right-=1
    for i in range(right,left-1,-1): # bottom
        matrix[bottom][i]=num
        num+=1
    bottom-=1
    for i in range(bottom,top-1,-1): # left
        matrix[i][left]=num
        num+=1
    left+=1
for r in matrix:
    print("The Matrix is:",r)
for i in matrix:
    print("The Un-Packed Elements:",*i)   # prints as unpacked elements'''
    

#  write a code to TRAVERSE 2-D matrix in a SPIRAL PATTERN 
# using DIVIDE-CONQUER APPROACH in a CLOCK-WISE DIRECTION and print the VISITED PATH
'''r=int(input("Enter the Row:"))
c=int(input("Enter the Column:"))
matrix=[]
print("Enter Elements as Matrix form:")
for i in range(r):
    row=list(map(int,input().split()))
    matrix.append(row)

top=left=0
bottom=c-1
right=r-1
while left<=right and top<=bottom:
    for i in range(left,right+1): # top
        print(matrix[top][i],end=" ")
    top+=1
    for i in range(top,bottom+1): # right
        print(matrix[i][right],end=" ")
    right-=1
    for i in range(right,left-1,-1): # bottom
        print(matrix[bottom][i],end=" ")
    bottom-=1
    for i in range(bottom,top-1,-1): # left
        print(matrix[i][left],end=" ")
    left+=1
    
    print(matrix)
for r in matrix:
    print("The Matrix is:",r)
for i in matrix:
    print("The Un-Packed Elements:",*i)   # prints as unpacked elements'''


# code to print DIAGNOL

'''r=int(input("Enter the Row:"))
c=int(input("Enter the Column:"))
matrix=[]
print("Enter Elements as Matrix form:")
for i in range(r):
    row=list(map(int,input().split()))
    matrix.append(row)

top=left=0
bottom=c-1
right=r-1
   
for i in range(min(r,c)):
    print(matrix[i][i],end=" ")'''


# code to print ANTI-DIAGONAL  
 
'''r=int(input("Enter the Row:"))
c=int(input("Enter the Column:"))
matrix=[]
print("Enter Elements as Matrix form:")
for i in range(r):
    row=list(map(int,input().split()))
    matrix.append(row)

top=left=0
bottom=c-1
right=r-1
   
for i in range(min(r,c)):
    print(matrix[i][i],end=" ")'''
 
 
# write a code to print all DIAGNOL ELEMENTS  
'''r=int(input("Enter the Row:"))
c=int(input("Enter the Column:"))
matrix=[]
print("Enter Elements as Matrix form:")
for i in range(r):
    row=list(map(int,input().split()))
    matrix.append(row)

top=left=0
bottom=c-1
right=r-1

for i in range(r+c-1):
    for j in range(r):
        for k in range(c):
            if j+k==i:
                print(matrix[j][k],end=" ")
    print()'''