import random
import time

class TrafficLightController:
    def __init__(self, base_green_time=30, adjustment=5, min_green_time=15):
        self.base_green_time = base_green_time
        self.current_green_time = base_green_time
        self.adjustment = adjustment
        self.min_green_time = min_green_time
        self.remaining_vehicles_threshold = 5

    def detect_remaining_vehicles(self):
        return random.randint(0, 10)

    def adjust_green_time(self, remaining_vehicles):
        if remaining_vehicles > self.remaining_vehicles_threshold:
            self.current_green_time += self.adjustment
            print(f"剩餘車輛: {remaining_vehicles} > {self.remaining_vehicles_threshold}，下次綠燈加長至 {self.current_green_time} 秒")
        elif remaining_vehicles < 3:
            old_time = self.current_green_time
            self.current_green_time = max(self.base_green_time, self.current_green_time - self.adjustment)
            if self.current_green_time < old_time:
                print(f"所有車輛通過，下次綠燈減少至 {self.current_green_time} 秒")
            else:
                print(f"所有車輛通過，綠燈已是最短 {self.current_green_time} 秒")
        else:
            print(f"剩餘車輛: {remaining_vehicles}，維持 {self.current_green_time} 秒")

    def run_cycle(self):
        print(f"綠燈開始，持續 {self.current_green_time} 秒...")
        time.sleep(1)  # 模擬綠燈時間
        remaining = self.detect_remaining_vehicles()
        print(f"綠燈結束，偵測剩餘車輛: {remaining}")
        self.adjust_green_time(remaining)
        print("紅燈開始... (模擬中)")
        time.sleep(1)  # 模擬紅燈時間