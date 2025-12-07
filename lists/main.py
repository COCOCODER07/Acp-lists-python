# Odd and even Number
n = int(input("Enter the number of terms:"))
list1 = []
even = []
odd = []
for i in range(n):
 list1.append(int(input()))
for j in list1:
 if j % 2==0:
   even.append(j)
 else:
   odd.append(j)
print(even)
print(odd)