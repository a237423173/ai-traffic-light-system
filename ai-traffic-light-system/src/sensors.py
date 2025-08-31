def generate_vehicle_count():
    import random
    return random.randint(0, 100)

def simulate_sensor_input():
    vehicle_count = generate_vehicle_count()
    return vehicle_count

def get_vehicle_flow():
    return simulate_sensor_input()