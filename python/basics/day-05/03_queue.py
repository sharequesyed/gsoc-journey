#A queue follows FIFO: First In, First Out.
#For queues, Python provides deque from the collections module.
from collections import deque

queue = deque()

# Enqueue
queue.append(10)
queue.append(20)
queue.append(30)

print(queue)

# Dequeue
print(queue.popleft())

print(queue)

"""Operation	Meaning
append(x)	Add at the rear
popleft()	Remove from the front
queue[0]	View front element
len(queue)	Check queue size"""