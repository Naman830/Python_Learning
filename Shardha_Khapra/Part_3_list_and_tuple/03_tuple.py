# tuple are ------------> immutable sequence of values

tup = (2, 1, 3, 1)
print(type(tup))
print(tup[0])

# not allowed 
# tup[0] = 5
# print(tup) #show errroor 

# It is importnat to use comma in last of the tuple to keep the value of tuple as a tuple
yoTup = (1,)
print(yoTup) 
print(type(yoTup))

# we use without comma it work as integer
stringTup = (1)
print(stringTup)
print(type(stringTup))