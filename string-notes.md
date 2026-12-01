# Python Strings: Concepts and Methods

My notes on strings. Type the examples myself and run them to remember.

---

## 1. What is a string?

A string is text inside quotes. Single, double or triple quotes all work.

```python
a = 'hello'
b = "hello"
c = """this string
can be on many lines"""
```

- Strings are **immutable**: they cannot be changed after they are created. Every "change" makes a **new** string.

```python
name = "hello"
name[0] = "H"        # ERROR: strings cannot be changed
name = "H" + name[1:]  # OK: makes a new string "Hello"
```

---

## 2. Indexing (getting one character)

Index starts at **0**. Negative index counts from the end.

```
text   =  p   y   t   h   o   n
index  =  0   1   2   3   4   5
neg    = -6  -5  -4  -3  -2  -1
```

```python
text = "python"
print(text[0])    # p
print(text[3])    # h
print(text[-1])   # n  (last character)
print(text[-2])   # o
```

`text[10]` gives an **IndexError** because the position doesn't exist.

---

## 3. Slicing (getting part of a string)

```
text[start : stop : step]
```

- **start**: where to begin (included). Default 0.
- **stop**: where to end (**NOT included**). Default is the end.
- **step**: how many to jump. Default 1. A negative step walks backward.

```python
text = "python"
print(text[0:3])    # pyt   (index 0,1,2)
print(text[2:])     # thon  (from 2 to the end)
print(text[:4])     # pyth  (from the start up to index 3)
print(text[:])      # python (a full copy)
print(text[::2])    # pto   (every 2nd character)
print(text[::-1])   # nohtyp (REVERSED)
print(text[-3:])    # hon   (last 3 characters)
```

**Remember:** in `[::-1]`, the `-1` is the **step** (after the second colon). It means "walk backwards."

Slicing never gives an error for out-of-range numbers: `"abc"[0:100]` gives `"abc"`.

---

## 4. Basic operations

```python
a = "Hello"
b = "World"

print(a + " " + b)      # Hello World  (join)
print(a * 3)            # HelloHelloHello  (repeat)
print(len(a))           # 5  (length)
print("H" in a)         # True  (check if present)
print("z" not in a)     # True
```

Looping through a string:

```python
for ch in "hello":
    print(ch)
```

Comparing: `"a" == "a"` is `True`. Case matters: `"Hello" == "hello"` is `False`.

---

## 5. Escape characters

| Code | Meaning |
|---|---|
| `\n` | new line |
| `\t` | tab |
| `\\` | a backslash |
| `\'` | single quote |
| `\"` | double quote |

```python
print("Hello\nWorld")
print("She said \"hi\"")
```

---

## 6. String formatting

**f-strings (use this always):**

```python
name = "Rishi"
age = 23
print(f"My name is {name} and I am {age}")
print(f"Next year I will be {age + 1}")
print(f"Pi is {3.14159:.2f}")    # 3.14  (2 decimal places)
```

Older ways (know they exist):

```python
print("My name is {}".format(name))
print("My name is %s" % name)
```

---

## 7. String methods

Remember: methods do NOT change the original string. They **return a new one**, so save the result.

```python
text = "hello"
text.upper()          # does nothing to text
text = text.upper()   # now text is "HELLO"
```

### Case methods

| Method | Example | Result |
|---|---|---|
| `upper()` | `"hello".upper()` | `HELLO` |
| `lower()` | `"HELLO".lower()` | `hello` |
| `title()` | `"hello world".title()` | `Hello World` |
| `capitalize()` | `"hello world".capitalize()` | `Hello world` |
| `swapcase()` | `"Hello".swapcase()` | `hELLO` |

### Cleaning methods

| Method | Example | Result |
|---|---|---|
| `strip()` | `"  hi  ".strip()` | `hi` (removes spaces on both sides) |
| `lstrip()` | `"  hi  ".lstrip()` | `hi  ` |
| `rstrip()` | `"  hi  ".rstrip()` | `  hi` |
| `replace(old, new)` | `"cat".replace("c", "b")` | `bat` |

### Searching methods

| Method | Example | Result |
|---|---|---|
| `find(x)` | `"hello".find("l")` | `2` (first position, or `-1` if not found) |
| `index(x)` | `"hello".index("l")` | `2` (gives an ERROR if not found) |
| `count(x)` | `"hello".count("l")` | `2` |
| `startswith(x)` | `"hello".startswith("he")` | `True` |
| `endswith(x)` | `"hello".endswith("lo")` | `True` |

### Splitting and joining

```python
sentence = "I love python"
words = sentence.split()          # ['I', 'love', 'python']
print(len(words))                 # 3  (word count)

csv = "a,b,c"
print(csv.split(","))             # ['a', 'b', 'c']

print(" ".join(words))            # I love python
print("-".join(["a", "b", "c"]))  # a-b-c
```

`split()` turns a string into a **list**. `join()` turns a list back into a **string**.

### Checking methods (return True or False)

| Method | True when |
|---|---|
| `isalpha()` | only letters |
| `isdigit()` | only digits |
| `isalnum()` | only letters and digits |
| `isspace()` | only spaces |
| `isupper()` | all letters are uppercase |
| `islower()` | all letters are lowercase |

```python
"abc".isalpha()     # True
"123".isdigit()     # True
"abc123".isalnum()  # True
"abc 123".isalnum() # False (space is not a letter or digit)
```

---

## 8. Important points to remember

1. Strings are **immutable**. Methods return a new string, so save the result.
2. Index starts at **0**. The last index is `len(text) - 1`, or just `-1`.
3. In slicing, **stop is not included**.
4. `[::-1]` reverses a string. The `-1` is the step.
5. `split()` makes a list, `join()` makes a string.
6. Use **f-strings** for formatting.
7. `find()` returns `-1` if not found, `index()` gives an error.

---

## 9. Practice programs

Try these without looking at the notes:

1. Reverse a string (slicing, then using a loop).
2. Check if a string is a palindrome ("madam" is, "hello" is not).
3. Count the vowels in a string.
4. Count the words in a sentence.
5. Capitalize the first letter of every word without using `title()`.
6. Check if two strings are anagrams (same letters, different order).
7. Remove all spaces from a string.
8. Find the most frequent character in a string.

Programs 2 and 6 are also common interview questions. Valid Palindrome and Valid Anagram on NeetCode are the same ideas.