# DSA Revision — Python
Beginner-to-interview practice: questions, logic, code, dry runs and complexity.

## Contents
1. List fundamentals and methods
2. Largest and smallest
3. Second largest distinct
4. Reverse
5. Sum
6. Linear search
7. Even and odd count
8. Move zeros
9. Remove duplicates
10. Left rotate by one
11. Right rotate by one
12. Left rotate by K (learning)
13. Roadmap

All examples use Python lists as arrays. Code blocks are independent. Complexity assumes constant-time indexing and numeric operations.

## Fundamentals
Index starts at 0; last index is len(a)-1. Traversal means visiting each element.
```python
a = [10, 20, 30, 40, 50]
print(a[0], a[-1])  # 10 50
for i in range(len(a)):
    print(a[i])
a[2] = 99  # update, not insertion
```
List methods (examples):
- append(60): add at end
- insert(2, 99): add at index 2
- extend([60, 70]): add multiple
- remove(20): remove first matching value
- pop(2): remove and return item at index 2; pop() removes last
- clear(): empty list
- index(30): first matching index
- count(20): number of occurrences
- sort(): sort in place; reverse(): reverse in place
- copy(): shallow copy
Mutating methods such as sort() and reverse() return None. remove() and index() raise ValueError if absent; pop() raises IndexError for invalid index.
Practice: Insert 99 at index 2 without insert(); append a placeholder, shift right from the end, then assign. Deletion by shifting left is another practice task.

## 1. Largest element
Question: Find the largest number without max().
```python
a = [10, 25, 7, 40, 15]
largest = a[0]
for i in range(len(a)):
    if a[i] > largest:
        largest = a[i]
print(largest)  # 40
```
Logic: Start with first element; replace when a larger value appears. Dry run: 10 -> 25 -> 25 -> 40 -> 40. Time O(n), auxiliary space O(1). Assumes nonempty input; check empty lists before indexing. Interview: maintain the maximum seen so far.

## 2. Smallest element
Question: Find the smallest without min().
```python
a = [10, 25, 7, 40, 15]
smallest = a[0]
for i in range(len(a)):
    if a[i] < smallest:
        smallest = a[i]
print(smallest)  # 7
```
Logic: Same as largest, but compare using <. Dry run: 10 -> 10 -> 7 -> 7 -> 7. Time O(n), space O(1). Nonempty input required.

## 3. Second largest distinct
Question: Find second largest distinct number without sorting or max().
```python
def second_largest(a):
    largest = second = float('-inf')
    for num in a:
        if num > largest:
            second = largest
            largest = num
        elif num != largest and num > second:
            second = num
    return None if second == float('-inf') else second

print(second_largest([10, 25, 7, 40, 15]))  # 25
```
Logic: When a new largest arrives, old largest becomes second. Otherwise update second only if distinct and larger. For integers, -infinity is a safe initial sentinel. Dry run (num, largest, second): (10,10,-inf), (25,25,10), (7,25,10), (40,40,25), (15,40,25). Time O(n), space O(1). All equal or fewer than two distinct values -> None. Sorting set(a) is an alternative but violates this problem's restrictions.

## 4. Reverse array
Question: Reverse without reverse() or slicing.
### Extra list
```python
a = [10, 20, 30, 40, 50]
rev = []
for i in range(len(a)-1, -1, -1):
    rev.append(a[i])
print(rev)  # [50, 40, 30, 20, 10]
```
Loop starts at last index and stops before -1. Time O(n), space O(n).
### In-place two pointers
```python
def reverse_array(a):
    left, right = 0, len(a)-1
    while left < right:
        a[left], a[right] = a[right], a[left]
        left += 1
        right -= 1
    return a
print(reverse_array([10, 20, 30, 40, 50]))
```
Swap 10 and 50, then 20 and 40; stop at middle. Output [50,40,30,20,10]. Time O(n), auxiliary space O(1). Modifies input.

## 5. Sum of elements
Question: Calculate sum without sum().
```python
a = [10, 20, 30, 40, 50]
total = 0
for num in a:
    total += num
print(total)  # 150
```
Dry run: total 0 -> 10 -> 30 -> 60 -> 100 -> 150. Time O(n), space O(1). Use total rather than sum to avoid shadowing built-in.

## 6. Linear search
Question: Return first index of target, or -1 if absent.
```python
def linear_search(a, target):
    for i in range(len(a)):
        if a[i] == target:
            return i
    return -1
print(linear_search([10, 25, 7, 40, 15], 40))  # 3
```
Compare each item to target; return immediately on match. No break needed after return. Dry run: 10 != 40, 25 != 40, 7 != 40, 40 == 40 -> 3. Best O(1), worst O(n), space O(1). Empty list -> -1.

## 7. Count even and odd
Question: Count even and odd values without count().
```python
a = [10, 25, 7, 40, 15, 22, 8]
even = odd = 0
for num in a:
    if num % 2 == 0:
        even += 1
    else:
        odd += 1
print(even, odd)  # 4 3
```
Remainder 0 means even; otherwise odd. Counts after each item: (1,0), (1,1), (1,2), (2,2), (2,3), (3,3), (4,3). Time O(n), space O(1).

## 8. Move zeros to end
Question: Move zeros to end in-place, preserving nonzero order.
```python
def move_zeros(a):
    start = 0
    for end in range(len(a)):
        if a[end] != 0:
            a[start], a[end] = a[end], a[start]
            start += 1
    return a
print(move_zeros([0, 1, 0, 3, 12]))  # [1, 3, 12, 0, 0]
```
start is next nonzero position; end scans. Skip 0, swap 1 to index 0, skip 0, swap 3 to index 1, swap 12 to index 2. Time O(n), auxiliary space O(1). Works for empty, all zeros, no zeros.

## 9. Remove duplicates from sorted array
Question: Remove duplicates in-place, no set or extra list.
```python
def remove_duplicates(a):
    if not a:
        return a
    start = 0
    for end in range(1, len(a)):
        if a[end] != a[start]:
            start += 1
            a[start] = a[end]
    del a[start+1:]
    return a
print(remove_duplicates([1, 1, 2, 2, 3, 4, 4, 5]))
# [1, 2, 3, 4, 5]
```
start tracks last unique position, end scans. Sorted input makes duplicates adjacent. When different, increment start and copy. Dry run: end 1 skip, 2 write 2, 3 skip, 4 write 3, 5 write 4, 6 skip, 7 write 5. Delete tail after start=4. Time O(n); O(1) algorithmic auxiliary space (Python list resizing may use internal memory). Unsorted input requires different logic.

## 10. Left rotate by one
Question: Rotate left once without slicing or extra list.
```python
a = [10, 20, 30, 40, 50]
if a:
    saved = a[0]
    for i in range(1, len(a)):
        a[i-1] = a[i]
    a[-1] = saved
print(a)  # [20, 30, 40, 50, 10]
```
Save first, copy each next item to previous index, put saved value at end. Dry run: [20,20,30,40,50] -> [20,30,30,40,50] -> [20,30,40,40,50] -> [20,30,40,50,50] -> [20,30,40,50,10]. Time O(n), space O(1).

## 11. Right rotate by one
```python
a = [10, 20, 30, 40, 50]
if a:
    last = a[-1]
    for i in range(len(a)-1, 0, -1):
        a[i] = a[i-1]
    a[0] = last
print(a)  # [50, 10, 20, 30, 40]
```
Save last, shift from right to left to avoid overwriting unread values, then place last at index 0. Dry run: [10,20,30,40,40] -> [10,20,30,30,40] -> [10,20,20,30,40] -> [10,10,20,30,40] -> [50,10,20,30,40]. Time O(n), space O(1).

## 12. Left rotate by K (current learning)
Question: Rotate left by 2 positions, without slicing or extra list.
```python
def left_rotate(a, k):
    if not a:
        return a
    k %= len(a)
    for _ in range(k):
        saved = a[0]
        for i in range(1, len(a)):
            a[i-1] = a[i]
        a[-1] = saved
    return a
print(left_rotate([10, 20, 30, 40, 50], 2))
# [30, 40, 50, 10, 20]
```
For nonnegative k, modulo avoids unnecessary full rotations. Outer loop repeats one rotation; inner loop shifts elements. Rotation 1: [20,30,40,50,10]; rotation 2: [30,40,50,10,20]. Time O(n*k') for k'=k%n, plus O(1) setup; space O(1). Negative k interpreted as equivalent right rotation by modulo. Next learn reversal algorithm O(n) time, O(1) auxiliary space.

## Interview revision
- Why initialize largest from a[0]? Handles all-negative input, unlike starting at 0; check empty first.
- Why two pointers? Track positions without an extra list.
- Why scan right-to-left for right shift? Avoid overwriting values before copying.
- Why sorted for adjacent duplicate removal? Equal values are adjacent.
- What does in-place mean? Modify the original structure using constant auxiliary space.
- What does return do? Exits the function immediately.
- Test empty, single element, all duplicates, negatives, target absent, k=0 and k>=n.

## Next roadmap (planned, not completed)
1. Finish rotation by K: repeated shifts, reversal technique, right rotation, edge cases.
2. Arrays: second smallest, frequency, missing number, pair sum, prefix sums, subarrays, Kadane.
3. Two pointers: sorted pair sum, palindrome, fast/slow pointers.
4. Sliding window: fixed and variable.
5. Strings: reverse, palindrome, anagrams, frequency, substring.
6. Searching and sorting: binary search, bubble, selection, insertion, merge, quick.
7. Recursion and backtracking.
8. Linked lists, stacks, queues, monotonic stack/queue.
9. Trees, BST, heaps/top K, graphs BFS/DFS, DSU, Prim and Kruskal.
10. Dynamic programming, mixed interview problems and mock interviews.
For each topic: definition, brute force, optimal approach, dry run, complexity, edge cases, interview questions and independent practice. Add Java parallels as we learn them.
