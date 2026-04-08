queue = [10, 20, 30]
if len(queue) == 0:
    print("Queue overflow! Cannot dequeue")
else:
    removed = queue.pop(0)
    print("Dequeue element:", removed)
print("Queue after dequeue:", queue)