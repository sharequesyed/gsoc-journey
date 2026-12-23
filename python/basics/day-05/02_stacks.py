#A stack follows LIFO: Last In, First Out.  

stack = []

# Push elements
stack.append(10)
stack.append(20)
stack.append(30)

print(stack)
print(len(stack))
print(stack[-1])
# Pop the last element
print(stack.pop())

print(stack)

""" Operation	    Meaning
append(x)	        Push an element
pop()	            Remove top element
stack[-1]	        View top element
len(stack)	        Check stack size
not stack	        Check whether empty"""