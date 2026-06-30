# Matrix operations
# PART A Given a matrix print its transpose
# PART B Diagonal Sums

rows = int(input("Enter number of rows:- "))
columns = int(input("Enter number of columns:- "))
arr = []
for i in range(rows):
    row = list(map(int,input(f"Enter elements of {i+1}th row:- ").split()))
    arr.append(row)

print("Transpose of Matrix:- ")
for i in range(columns):
    for j in range(rows):
        print(arr[j][i],end=" ")
    print()

if rows == columns :
    primary_sum = 0
    secondary_sum = 0
    for i in range(rows):
        primary_sum += arr[i][i]
        secondary_sum += arr[i][rows-1-i]
    print("Primary Sum:- ",primary_sum)
    print("Secondary Sum:- ", secondary_sum)
else:
    print("Diagonal Sum can only be calculated for a square matrix.")





