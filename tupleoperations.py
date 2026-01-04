#create tuple with different types
tuplex = ("tuple", False, 3.2, 1)
print(tuplex)

#create tuple
tuplex = (4, 6, 2, 3, 8, 1)
print(tuplex)
#tuples are immutable so they can not have or you can not add new elements or operations to them but if you add + it creates a new tuple
tuplex = tuplex + (9,)
print(tuplex)

#counts numbers of occurence
tuple1 = (50, 10, 60, 70, 50)
print(tuple1.count(50))

#create tuple
tuplex = (2, 4, 3, 5, 6, 7, 8, 6, 1)
#used tuple[start:stop] the start index is inclusive
_slice = tuplex[3:5]
print(_slice)
#if start not defined then
_slice = tuplex[:6]
print(_slice)