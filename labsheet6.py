#display.py
s={1,2,3,4}
print("elements are:",s)
#diffdatatype.py
s={4,"python",4.56,True}
print("set with different datatypes:",s)
#add.py
s={1,2,3}
s.add(9)
print("set after adding an element:",s)
#addmultiple.py
s={1,2,3}
s.update([4,5,6])
print("set after adding multiple elements:",s)
#remove.py
s={1,2,3,4,5}
s.remove(2)
print("set after removing an element:",s)
#discard.py
s={1,2,3,4,5}
s.discard(10)
print("set after discarding an element:",s)
#clear.py
s={1,2,3,4,5}
s.clear()
print("set after clearing all elements:",s)
#elementexixts.py
s={1,2,3,4,5}
print(2 in s)
print(7 in s)
#length.py
s={1,2,3,4,5}
print("length :",len(s))
#iterate.py
s={"cars","bikes","autos"}
for vehicle in s:
    print(vehicle)
#union.py
a={1,2,3}
b={4,5,6}
print("union:",a.union(b))
#intersection.py
a={1,2,3,4}
b={3,4,5,6}
print("intersection:",a.intersection(b))
#difference.py
a={1,2,3,4}
b={3,4,5,6}
print("difference:",a.difference(b))
#symmetricdifference.py
a={1,2,3,4}
b={3,4,5,6}
print("symmetric difference:",a.symmetric_difference(b))
#subset.py
a={1,2}
b={1,2,3,4,5}
print("is a subset of b:",a.issubset(b))
#superset.py
a={1,2,3,4,5}
b={1,2}
print("is a superset of b:",a.issuperset(b))
#disjoint.py
a={1,2,3}
b={4,5,6}
print(a.isdisjoint(b))
#remove.py
s1={1,2,3,4,5}
s2={2,3}
s1.difference_update(s2)
print("after difference :",s1)
#powerset.py
def powerset(s):
    from itertools import chain, combinations
    return list(chain.from_iterable(combinations(s, r) for r in range(len(s)+1)))
s={1,2,3}
print("powerset:",powerset(s))
#cartesianproduct.py
s1={1,2,3}
s2={'a','b','c'}
cartesian_product={(a,b) for a in s1 for b in s2}
print("cartesian product:",cartesian_product)
#count.py
s={1,1,2,2,2,3,4,4,5}
distinct_count=len(s)
print("distinct element:",distinct_count)
#duplicate.py
s=[1,2,2,3,4,4,5]
distinct_set=set(s)
duplicates=[x for x in s if s.count(x)>1]
duplicates=set(duplicates)
print("duplicate elements:",duplicates)
#removeduplicate.py
s=[1,2,2,3,4,4,5]
distinct_set=set(s)
print("without duplicates:",distinct_set)
#stringtochar.py
s="python"
char_set=set(s)
print("set of characters:",char_set)
#commonletters.py
s1="python"
s2="vscode"
common=set(s1).intersection(set(s2))
print("common letters:",common)
#uniqueletters.py
s="programming in python is easy then why not learn python"
words=s.split()
unique_words=set(words)
print("unique words:",unique_words)
#anagram.py
s1="act"
s2="cat"
if set(s1)==set(s2):
    print(f"{s1} and {s2} are anagrams")
else:
    print(f"{s1} and {s2} are not anagrams")
#frozen.py
s=frozenset([1,2,3,4,5])
print("frozenset elements:",s)
#maxmin.py
s={10,20,30,40,50}
print("maximum:",max(s))
print("minimum:",min(s))
#setoperation.py
s1={1,2,3,4,5}
s2={4,5,6,7,8}
print("union:",s1.union(s2))
print("intersection:",s1.intersection(s2))
print("difference:",s1.difference(s2))
print("symmetric difference:",s1.symmetric_difference(s2))
print("set1:",s1)
print("set2:",s2)

