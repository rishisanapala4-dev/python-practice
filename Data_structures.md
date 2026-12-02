# Python Built-in Data Structures

Four main ones: **list, tuple, set, dict**. Type every example and run it.

| | list | tuple | set | dict |
|---|---|---|---|---|
| Brackets | `[ ]` | `( )` | `{ }` | `{key: value}` |
| Ordered | Yes | Yes | No | Yes (insertion order) |
| Changeable (mutable) | Yes | **No** | Yes | Yes |
| Duplicates | Allowed | Allowed | **Not allowed** | Keys must be unique |
| Index access `x[0]` | Yes | Yes | **No** | By key `x["a"]` |

Which one to use:
- Need an ordered collection you will change -> **list**
- Fixed data that should not change -> **tuple**
- Need unique items or fast "have I seen this?" checks -> **set**
- Need to look things up by a name/key, or count things -> **dict**

---

## 1. List

```python
nums = [10, 20, 30, 20]
print(nums[0])      # 10
print(nums[-1])     # 20 (last)
print(nums[1:3])    # [20, 30] (slicing works like strings)
print(len(nums))    # 4
nums[0] = 99        # lists CAN be changed
```

### Methods

| Method | What it does | Example |
|---|---|---|
| `append(x)` | add x at the end | `nums.append(5)` |
| `insert(i, x)` | add x at position i | `nums.insert(0, 5)` |
| `extend(list2)` | add all items of another list | `nums.extend([1, 2])` |
| `remove(x)` | remove the first x (error if not found) | `nums.remove(20)` |
| `pop()` | remove and return the last item | `nums.pop()` |
| `pop(i)` | remove and return the item at index i | `nums.pop(0)` |
| `index(x)` | position of the first x (error if not found) | `nums.index(30)` |
| `count(x)` | how many times x appears | `nums.count(20)` |
| `sort()` | sort the list itself (changes the list) | `nums.sort()` |
| `reverse()` | reverse the list itself | `nums.reverse()` |
| `copy()` | make a copy | `b = nums.copy()` |
| `clear()` | remove everything | `nums.clear()` |

### Useful built-in functions on lists

```python
len(nums)       # number of items
sum(nums)       # total
min(nums)       # smallest
max(nums)       # largest
sorted(nums)    # NEW sorted list, original unchanged
sorted(nums, reverse=True)   # descending
```

**sort() vs sorted():**
- `nums.sort()` changes `nums` and returns `None`. Don't write `x = nums.sort()`.
- `sorted(nums)` returns a new list and leaves `nums` as it was.

### Looping and list comprehension

```python
for n in nums:
    print(n)

for i, n in enumerate(nums):     # index and value together
    print(i, n)

squares = [n * n for n in nums]              # [100, 400, ...]
evens = [n for n in nums if n % 2 == 0]      # with a condition
```

### Copy trap

```python
a = [1, 2, 3]
b = a            # NOT a copy, both names point to the same list
b.append(4)
print(a)         # [1, 2, 3, 4]  (a changed too!)

b = a.copy()     # a real copy (or a[:])
```

---

## 2. Tuple

Like a list, but **cannot be changed**.

```python
point = (10, 20)
print(point[0])     # 10
point[0] = 5        # ERROR
single = (5,)       # one-item tuple needs the comma
```

### Methods (only two)

| Method | What it does |
|---|---|
| `count(x)` | how many times x appears |
| `index(x)` | position of the first x |

### Unpacking (very common)

```python
x, y = (10, 20)     # x = 10, y = 20
a, b = b, a         # swap two variables
```

Use tuples for fixed data like coordinates, or when returning several values from a function. A tuple can be used as a dict key or put in a set, but a list cannot.

---

## 3. Set

Unique items only, no order, no indexing.

```python
s = {1, 2, 3, 2, 1}
print(s)            # {1, 2, 3}
empty = set()       # NOTE: {} makes an empty DICT, not a set
```

### Methods

| Method | What it does | Example |
|---|---|---|
| `add(x)` | add one item | `s.add(4)` |
| `remove(x)` | remove x (error if missing) | `s.remove(1)` |
| `discard(x)` | remove x (no error if missing) | `s.discard(9)` |
| `pop()` | remove and return a random item | `s.pop()` |
| `clear()` | remove everything | `s.clear()` |
| `x in s` | check if present (very fast) | `3 in s` |

### Math operations

```python
a = {1, 2, 3}
b = {3, 4, 5}
a | b     # union: {1, 2, 3, 4, 5}
a & b     # intersection (common): {3}
a - b     # difference (in a, not in b): {1, 2}
a ^ b     # in one but not both: {1, 2, 4, 5}
```

### Most common uses

```python
nums = [1, 2, 2, 3, 3]
unique = set(nums)             # remove duplicates: {1, 2, 3}
unique_list = list(set(nums))  # back to a list

len(nums) != len(set(nums))    # True if the list has duplicates
```

The second use is the **Contains Duplicate** idea. Checking `x in set` is much faster than `x in list` for big data.

---

## 4. Dict

Stores **key: value** pairs. Look up values by key.

```python
student = {"name": "Rishi", "age": 23}
print(student["name"])          # Rishi
student["city"] = "Srikakulam"  # add a new key
student["age"] = 24             # update an existing key
del student["city"]             # delete a key
print("name" in student)        # True (checks KEYS)
print(len(student))             # 2
```

`student["xyz"]` gives a **KeyError** if the key is missing. Use `.get()` to be safe.

### Methods

| Method | What it does | Example |
|---|---|---|
| `get(k)` | value, or `None` if the key is missing | `student.get("x")` |
| `get(k, default)` | value, or default if missing | `student.get("x", 0)` |
| `keys()` | all keys | `student.keys()` |
| `values()` | all values | `student.values()` |
| `items()` | all (key, value) pairs | `student.items()` |
| `pop(k)` | remove key and return its value | `student.pop("age")` |
| `update(d2)` | add/overwrite from another dict | `student.update({"age": 25})` |
| `setdefault(k, v)` | add the key with v only if missing | `student.setdefault("x", 0)` |
| `clear()` | remove everything | `student.clear()` |

### Looping

```python
for key in student:                 # keys
    print(key)

for key, value in student.items():  # both (most common)
    print(key, value)
```

### Counting pattern (VERY common in interviews)

```python
text = "banana"
count = {}
for ch in text:
    count[ch] = count.get(ch, 0) + 1
print(count)    # {'b': 1, 'a': 3, 'n': 2}
```

Shortcut with `Counter`:

```python
from collections import Counter
print(Counter("banana"))    # Counter({'a': 3, 'n': 2, 'b': 1})
```

This is the idea behind **Valid Anagram**: count the letters in both words and compare the counts.

### Dict comprehension

```python
squares = {n: n * n for n in range(1, 4)}    # {1: 1, 2: 4, 3: 9}
```

---

## 5. Converting between them

```python
list("abc")            # ['a', 'b', 'c']
tuple([1, 2, 3])       # (1, 2, 3)
set([1, 2, 2, 3])      # {1, 2, 3}
list({1, 2, 3})        # [1, 2, 3]
dict([("a", 1), ("b", 2)])   # {'a': 1, 'b': 2}
```

---

## 6. Speed (why DSA cares)

| Operation | list | set / dict |
|---|---|---|
| `x in ...` (search) | slow (checks one by one) | **fast** (instant) |
| Add at the end | fast | fast |
| Get by index / key | fast | fast |

This is why many DSA problems use a **set or dict** to remember what has been seen. It turns a slow nested-loop solution into a fast single-loop one.

---

## 7. Points to remember

1. List `[]` changeable, tuple `()` fixed, set `{}` unique, dict `{k: v}` key-value.
2. `{}` is an empty **dict**. Use `set()` for an empty set.
3. `sort()` changes the list and returns None. `sorted()` returns a new list.
4. `b = a` does not copy a list. Use `a.copy()` or `a[:]`.
5. `x in set/dict` is fast, `x in list` is slow.
6. `dict[key]` gives an error if the key is missing. `dict.get(key)` does not.
7. Sets and dict keys must be unchangeable (a tuple is fine, a list is not).
8. `for k, v in d.items()` is the standard way to loop a dict.

---

## 8. Practice programs

1. Remove duplicates from a list.
2. Find the second largest number in a list.
3. Count how many times each word appears in a sentence (dict).
4. Check if a list has duplicates (set).
5. Find the common items of two lists (set).
6. Swap the keys and values of a dict.
7. Group words by their first letter into a dict of lists.
8. Reverse a list without using `reverse()` or slicing.