#sets are unordered collection of data items that are unique and immutable. They are defined by using curly braces {}
#  or the set() function. Sets are mutable, meaning you can add or remove elements from a set after it has been created
# . However, the elements themselves must be immutable (e.g., numbers, strings, tuples).
# Sets are commonly used for operations like union, intersection, and difference, which are based on the mathematical concept of sets.
# Here are some examples of how to use sets in Python:
a={1,2,8,9}
a.add(100)
print(a)
a.update({11,12,13})
print(a)