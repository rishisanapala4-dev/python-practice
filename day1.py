# Reverse a string (for example "hello" becomes "olleh").

# name = "olleh"
# print(name[::-1])

name = "hello"
print(name[::1])    # hello   (forward, step 1)
print(name[::-1])   # olleh   (backward, step -1)
print(name[::2])    # hlo     (every 2nd character)
print(name[1:4])    # ell     (start 1, stop 4)
print(name[-1])     # o       (a single -1 with no colons = last character)