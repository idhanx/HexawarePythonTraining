from collections import deque

enrolled = []
undo = []
waitlist = deque([201, 202])


def enroll(eid):
    enrolled.append(eid)
    undo.append(eid)


enroll(101)
enroll(102)

if undo:
    last = undo.pop()
    enrolled.pop()
    print("Undone:", last)

if waitlist:
    admitted = waitlist.popleft()
    enroll(admitted)
    print("Admit:", admitted)

print("Enrolled:", enrolled)
print("Waitlist:", list(waitlist))
