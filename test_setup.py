current_floor = 1
floor_queue = []

def process_selection(target_floor):
    global current_floor
    if target_floor != current_floor and target_floor not in floor_queue:
        floor_queue.append(target_floor)
        floor_queue.sort() # Real lifts go in order
        speak(f"Floor {target_floor} added to queue. Current floor is {current_floor}.")