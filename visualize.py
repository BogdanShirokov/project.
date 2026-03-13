import json
import matplotlib.pyplot as plt

def build_plots():
    try:
        with open("data.json", "r", encoding="utf-8") as f:
            data_list = json.load(f)
    except FileNotFoundError:
        print("Ошибка: Сначала запусти main.py!")
        return


    times = [r["time"] for r in data_list]
    temps = [r["temp"] for r in data_list]
    powers = [r["power"] for r in data_list]
    energies = [r["energy"] for r in data_list]

    fig, (ax_temp, ax_pid) = plt.subplots(2, 1, figsize=(10, 8))
    plt.subplots_adjust(hspace=0.4)

    ax_temp.plot(times, temps, color='red', label='Текущая T (°C)')
    ax_temp.axhline(y=500, color='green', linestyle='--', label='Цель (500°C)')
    ax_temp.set_title("Работа ПИД-регулятора: Удержание температуры")
    ax_temp.set_ylabel("Градусы Цельсия")
    ax_temp.legend()
    ax_temp.grid(True)


    ax_pid.fill_between(times, powers, color='orange', alpha=0.3)
    ax_pid.plot(times, powers, color='darkorange', label='Мощность нагрева (%)')
    ax_pid.set_title("Управляющий сигнал контроллера")
    ax_pid.set_xlabel("Время (секунды)")
    ax_pid.set_ylabel("% мощности")
    ax_pid.legend()
    ax_pid.grid(True)

    plt.show()

if __name__ == "__main__":
    build_plots()