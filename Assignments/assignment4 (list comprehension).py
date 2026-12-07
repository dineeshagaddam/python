#Q1. Store Even and Odd Numbers
#Given a list of numbers, create two separate lists:
a = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
even=[i for i in a if i%2==0]
print(even)
odd=[i for i in a if i%2==1]
print(odd)
#Q2. Store Positive and Negative Numbers
#Given a list of numbers, create two separate lists:
a = [10, -5, 20, -8, 0, 15, -3, 7]
pos=[ i for i in a if i>0]
neg=[i for i in a if i<0]
print(pos)
print(neg)
#Q3. Store Prime Numbers
#Given a list of numbers, create a new list containing only prime numbers.
a = [2, 4, 5, 8, 11, 15, 17, 20, 23, 29]
p=[i for i in a if len([j for j in range(1,i+1) if i%j==0])==2]
print(p)
#Q4. Find Squares and Cubes
#Given a list of numbers, create two separate lists:
a = [1, 2, 3, 4, 5, 6]
squares=[ i **2 for i in a]
cubes=[ i**3 for i in a]
print(squares)
print(cubes)
#Q5. Filter Numbers Divisible by Both 3 and 5
#Given a list of numbers, create a new list containing numbers that are divisible by both 3 and 5.
a = [10, 15, 20, 30, 45, 50, 60, 75, 90]
a1=[i for i in a if i%3==0 and i%5==0]
print(a1)
#Another containing the cubes of all numbers.
cubes=[i **3 for i in a]
print(cubes)
#One containing the squares of all numbers.
sq=[i**2 for i in a]
print(sq)
#Another containing negative numbers.
neg=[i for i in a if i<0]
print(neg)
#One containing positive numbers.
pos=[i for i in a if i>0]
print(pos)
#Another containing only odd numbers.
odd=[i for i in a if i%2==1]
print(odd)
#One containing only even numbers.
even=[i for i in a if i%2==0]
print(even)