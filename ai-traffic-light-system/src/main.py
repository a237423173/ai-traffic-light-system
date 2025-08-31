from controller import TrafficLightController

def main():
    traffic_light_controller = TrafficLightController()
    for _ in range(5):  # 模擬5個循環
        traffic_light_controller.run_cycle()
        print("--- 下一個循環 ---")
        
if __name__ == "__main__":
    main()