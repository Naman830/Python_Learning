# indexing:- helps us to tell the position of the chracter 
# we cannot change the value with the help of indexing 

str = "Yo Naman"
ch = str[0] # accesing chracter written in bracket
print(ch)


# Slicing:- accesing part of a string
# str[starting_index : ending_index] and ending index is not included

# POSITIVE SLICING
slicing = "Naman Singla"
print(slicing[0 : 5])

# For going till last index
print(slicing[6 : len(slicing)])
print(slicing[6 : ])

# for starting index 
print(slicing[ : 5])

# NEGATIVE SLICING
# start from -1 and getting -2 -3 -4 for getting backward
negativeSlicing = "Apple"
print(negativeSlicing[-5 : -2])