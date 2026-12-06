a = {1, 2, 3, 4, 5}
b = {4, 5, 6, 7, 8}

# 1. discard()
a.discard(3)
print("Discard:", a)

# 2. pop()
print("Pop:", a.pop())
print("After pop:", a)

# 3. update()
a.update(b)
print("Update:", a)

# 4. symmetric_difference()
print("Symmetric Difference:", a.symmetric_difference(b))

# 5. symmetric_difference_update()
a.symmetric_difference_update(b)
print("Symmetric Difference Update:", a)

# 6. intersection_update()
a.intersection_update(b)
print("Intersection Update:", a)

# 7. difference_update()
a.difference_update(b)
print("Difference Update:", a)

# 8. issubset()
x = {1, 2}
y = {1, 2, 3, 4}
print("Is Subset:", x.issubset(y))

# 9. issuperset()
print("Is Superset:", y.issuperset(x))

# 10. isdisjoint()
p = {1, 2}
q = {5, 6}
print("Is Disjoint:", p.isdisjoint(q))

# 11. clear()
a.clear()
print("Clear:", a)