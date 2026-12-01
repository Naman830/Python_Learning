age = int(input("whats your age: "))

if(age > 18): 
    print("Yes you are elgible")
else:
    print("no you are not")

# ===============================

light = input("which light is there: ")
light = light.lower()

if(light == "green"):
    print("go")
elif(light == "yellow"):
    print("wait for sec")
elif(light == "red"):
    print("don't move")
else:
    print("There is no such light enter correct light")

# there is a nesting concept we can write condition in condition statement which help in writing proggrams