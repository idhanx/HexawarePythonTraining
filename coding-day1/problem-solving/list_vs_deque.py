from collections import deque

# Plain list
queue = [101, 102, 103]
print(queue.pop(0))
queue.append(104)
print(queue)
stack = []
stack.append(1)
stack.append(2)
print(stack.pop())

# collections.deque
queue = deque([101, 102, 103])
print(queue.popleft())
queue.append(104)
print(list(queue))
stack = deque()
stack.append(1)
stack.append(2)
print(stack.pop())
