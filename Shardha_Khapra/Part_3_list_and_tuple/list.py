# we won't write multiple values data like this so there is list which help to write multiple values 
marks1 = 99.5
marks2 = 87.5
marks3 =            75.6

# we can store multiple values in our single list
# it can store elements of different types

# strings -------------> immutable
# list ----------------> mutable

marks = ["Naman", 99.5, True]
print(marks)

# list is mutable
marks[0] = "Karan"
print(marks)

# =================================================================================

# List Slicing
# list_name[starting_indx : ending_indx] ending indx is not included
# both in positive and negative slicing is possible

slicing_marks = [80,70,60,50,40,30,20,10,0]
print(slicing_marks[0 : 4])