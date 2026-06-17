# fruits=["Apple", "Mango", "Strawberry"]
# mixed=[10,'Hello',3.14,True]
# empty=[]
# matrix=[[1,2],[3,4]]
# nums=[1,2,2,3,4,5]
# print(fruits)
# print(mixed)
# print(empty)
# print(matrix)
# print(nums)

# fruits = ["Apple","Apple","Mango", "Strawberry"]
# print(fruits[0])
# print(fruits[1])

# Negative indexing
# print(fruits[-1])

# Slicing
# print(fruits[0:2])

# Change items
# fruits[1] = 'Orange'
# fruits[1:3] = ['Pineapple', 'Guava']

# fruits.insert(1, 'Peach')
# fruits.extend(['Plum'])

# print(fruits)

# Remove an existing item
# fruits.remove('Peach')
# print(fruits)

# fruits.pop()
# print(fruits)

# days=('mon','tue','wed','thu')
# print(days)
# print(days[1])
# print(days[-1])
# Days=list(days)
# print(Days)

# nums={1,2,3,4}
# fruits={'apple','banana','mango'}
# print(nums)
# print(fruits)
# Fruits={'apple','apple','banana','mango'}
# print(Fruits)
# fruit={4,'banana','mango'}
# print(fruit)
# emails=['a@b.com','c@d.com','e@f.com']
# unique=list(set(emails))
# print(unique)

# S={1,2,3,4,5,6,7,8,9}
# S.add(10)
# print(S)
# S.remove(4)
# print(S)
# S.discard(1)
# print(S)
# S.pop()
# S.clear()
# print(S)

A={2,4,6,8}
B={4,6,14,16}
print(A|B)
print(A-B)
print(A^B)
print(A&B)