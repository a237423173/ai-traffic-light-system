def log_message(message):
    with open("traffic_light_log.txt", "a") as log_file:
        log_file.write(message + "\n")

def load_config(config_file):
    import json
    with open(config_file, "r") as file:
        return json.load(file)

def save_config(config_file, config_data):
    import json
    with open(config_file, "w") as file:
        json.dump(config_data, file, indent=4)