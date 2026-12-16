import sys

i = int(input("Enter the number : "))

print("Datatype : ",type(i))
print("Memory address : ",id(i))
print("Size in bytes : ",sys.getsizeof(i))