lst = [ 
10,10,20,30,40,50
]

# length 
print(len(lst))
# insert
lst.insert(2,15)
print(lst)
# extend 
lst.extend([60,70,80])
print(lst)
# nested list
nested_list = [[1,2,3],[4,5,6],[7,8,9]]
print(nested_list[0][1])
# remove
lst.remove(10)
# pop
lst.pop(2)
# clear
lst.clear()
print(lst)
# del
lst = [10,20,30,40,50]
del lst[1]
print(lst)
# sort
lst = [50,20,30,10,40]
lst.sort()
# reverse
lst.reverse()
print(lst)
# count
print(lst.count(10))    
# index
print(lst.index(30))
# copy
lst_copy = lst.copy()