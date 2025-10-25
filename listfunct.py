lis=[1,2,"Bhavana",[1,4,3],(5,8,"hey")]
# print(lis)
"--Adding values to lis"
lis.append("Hehe")
# print(lis)

# lis.append("haha","kiki")   # TypeError: list.append() takes exactly one argument (2 given)

lis.append(["haha","kiki"])    
# print(lis)    #[1, 2, 'Bhavana', [1, 4, 3], (5, 8, 'hey'), 'Hehe', ['haha', 'kiki']]


#lis.extend("gee","haaa")   #TypeError: list.extend() takes exactly one argument (2 given)

lis.extend(["haha","kiki","gira"])
# print(lis)     #[1, 2, 'Bhavana', [1, 4, 3], (5, 8, 'hey'), 'Hehe', 'haha', 'kiki', 'gira']

"""
--> APPEND:
when we add the items using append with a list[] in to a list it gives o/p as a list in a list

-->EXTEND:
when we add the items using extend with a list[] in to a list it gives o/p as a individual items in a list

So, the indexing gets differ in both of them
"""

"--remove"
# print(lis.remove("Bhavana"))  # None

# lis.remove("Bhavana")
print(lis)   #[1, 2, [1, 4, 3], (5, 8, 'hey'), 'Hehe', ['haha', 'kiki'], 'haha', 'kiki', 'gira']

# lis.remove("kiki")
print(lis)   #[1, 2, 'Bhavana', [1, 4, 3], (5, 8, 'hey'), 'Hehe', ['haha', 'kiki'], 'haha', 'gira']   

"""
Here individual "kiki" is removed noth the one in list within a list, so it won't remove items directly nested lists. 
"""
# lis.remove(4)   # ValueError: list.remove(x): x not in list
print(lis)   

# lis.clear()
print(lis)     # [] --> clears all items and gives empty list