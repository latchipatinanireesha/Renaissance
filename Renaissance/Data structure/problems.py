
# 1. Reverse a List
nums = [1, 2, 3, 4, 5]
reversed_list = []
for i in range(len(nums)-1, -1, -1):
    reversed_list.append(nums[i])
print("Original:", nums)
print("Reversed:", reversed_list)


# 2. Sum of List Elements
nums = [5, 10, 15]
total = 0
for n in nums:
    total += n
print( total)


# 3. Find Maximum in a List
nums = [5, 10, 3, 12, 7]
max_num = nums[0]
for n in nums:
    if n > max_num:
        max_num = n
print( max_num)


# 4. Count Occurrences of an Element
nums = [1, 2, 2, 3, 2, 4]
target = 2
count = 0
for n in nums:
    if n == target:
        count += 1
print((target,count))

# 5. Using Set to Find Unique Elements
nums = [1, 2, 2, 3, 4, 4, 5]
unique_nums = set(nums)
print( unique_nums)


# 6. Dictionary to Count Frequency
nums = [1, 2, 2, 3, 2, 4]
freq = {}
for n in nums:
    if n in freq:
        freq[n] += 1
    else:
        freq[n] = 1
print( freq)
-
# 7. Stack Using List
stack = []
stack.append(10)
stack.append(20)
stack.append(30)
print("Stack after push:", stack)
stack.pop()
print("Stack after pop:", stack)


# 8. Queue Using deque
from collections import deque
queue = deque()
queue.append(10)
queue.append(20)
queue.append(30)
print("Queue after enqueue:", queue)
queue.popleft()
print("Queue after dequeue:", queue)


# 9. Tuple Example
person = ("Alice", 25, "Engineer")
print("Name:", person[0])
print("Age:", person[1])
print("Profession:", person[2])


# 10. Nested List (Matrix)
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
for row in matrix:
    for item in row:
        print(item, end=" ")
    print()




# 13. Factorial Using Loop
num = 5
fact = 1
for i in range(1, num+1):
    fact *= i
print(f"Factorial of {num} is {fact}")


# 14. Fibonacci Series
n = 10
a, b = 0, 1
for _ in range(n):
    print(a, end=" ")
    a, b = b, a + b
print()


# 15. Simple Expense Tracker (List, Tuple, Set, Stack)
expenses = []
undo_stack = []
categories = set()
def add_expense(name, amount, category):
    exp = (name, amount, category)
    expenses.append(exp)
    undo_stack.append(exp)
    categories.add(category)
add_expense("Coffee", 3.5, "Food")
add_expense("Movie", 12, "Entertainment")
print("Expenses:", expenses)
print("Categories:", categories)


# 18. Matrix Addition
A = [[1,2],[3,4]]
B = [[5,6],[7,8]]
result = [[0,0],[0,0]]
for i in range():
    for j in range():
        result[i][j] = A[i][j] + B[i][j]
print( result)
