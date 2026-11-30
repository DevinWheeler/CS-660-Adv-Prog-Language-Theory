import threading

memory = {}
active = set()
lock = threading.Lock()
next_id = 1


def allocate(name):
    global next_id
    with lock:
        obj_id = next_id
        next_id += 1
        memory[obj_id] = False
        active.add(obj_id)
        print(f'{name} allocated object {obj_id}')
        return obj_id


def release(obj_id, name):
    with lock:
        active.remove(obj_id)
        print(f'{name} released object {obj_id}')


def cleanup():
    with lock:
        print('Starting mark-and-sweep cleanup')
        for obj_id in active:
            memory[obj_id] = True  # Mark objects still in use
        for obj_id in list(memory):
            if not memory[obj_id]:
                del memory[obj_id]  # Sweep unused objects
                print(f'Reclaimed object {obj_id}')
            else:
                memory[obj_id] = False  # Reset for next cleanup
        print(f'Objects remaining: {len(memory)}')


def worker(name):
    first = allocate(name)
    allocate(name)  # Keep this object active
    release(first, name)


threads = [threading.Thread(target=worker, args=(f'Thread {i}',)) for i in range(1, 4)]
for thread in threads:
    thread.start()
for thread in threads:
    thread.join()

cleanup()
