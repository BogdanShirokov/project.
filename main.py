import json
import csv
from pechka import IndustrialFurnace
from controller import TemperatureController

def run_simulation():
    
    oven = IndustrialFurnace("Вулкан-ТМ", 1200, 5.0, 300, "Сталь")
    pid = TemperatureController(oven, kp=0.1, ki=0.01, kd=0.05)
    
    target = 500
    pid.set_point(target)
    
    print(f"=== Моделирование работы: {oven.name} ===")
    print(f"Цель: {target}°C | Мощность: {oven.power} кВт")
    
    history = []
    
    
    for t in range(400):
        time_sec = t * 10
        power_val = pid.regulate(time_step=10)
        
        current_temp = oven.get_temperature()
        
       
        record = {
            "time": time_sec,
            "temp": current_temp,
            "power": round(power_val * 100, 1), 
            "energy": oven.energy_consumption
        }
        history.append(record)
        
      
        if t % 40 == 0:
            print(f"Время: {time_sec}с | Т: {current_temp}°C | Мощность: {record['power']}%")

    with open("data.json", "w", encoding="utf-8") as f:
        json.dump(history, f, indent=4)
        
    with open("data.csv", "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["time", "temp", "power", "energy"])
        writer.writeheader()
        writer.writerows(history)

    print("-" * 30)
    print(f" Итоговая T: {oven.get_temperature()}°C")
    print(f"Расход энергии: {oven.energy_consumption} кВт*ч")
    print("Данные сохранены в data.json и data.csv")

if __name__ == "__main__":
    run_simulation()