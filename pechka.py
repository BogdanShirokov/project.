import datetime

class IndustrialFurnace:
    def __init__(self, name, max_temp, volume, power, material):

        self.name = name
        self.material = material
        
        self.max_temp = max_temp
        self.volume = volume
        self.power = power
        
        self.__current_temp = 20.0  
        self.__total_energy_kwh = 0.0 
        self.__is_active = False


    @property
    def max_temp(self):
        return self.__max_temp

    @max_temp.setter
    def max_temp(self, value):
        if value < 100 or value > 3000:
            raise ValueError("Макс. температура должна быть в диапазоне 100-3000°C")
        self.__max_temp = value

    @property
    def volume(self):
        return self.__volume

    @volume.setter
    def volume(self, value):
        if value <= 0:
            raise ValueError("Объем должен быть положительным")
        self.__volume = value

    @property
    def power(self):
        return self.__power

    @power.setter
    def power(self, value):
        if value <= 0:
            raise ValueError("Мощность должна быть положительной")
        self.__power = value

    @property
    def energy_consumption(self):
        """Возвращает общее количество потребленной энергии в кВт*ч."""
        return round(self.__total_energy_kwh, 2)

    @property
    def efficiency_index(self):
        """Вычисляемое свойство: индекс эффективности (мощность на объем)."""
        return round(self.__power / self.__volume, 2)

    def get_temperature(self):
        """Метод для датчика (получить текущую температуру)."""
        return round(self.__current_temp, 1)

    def heat(self, control_signal, time_step=1):
        """
        Имитация нагрева.
        control_signal: сигнал от ПИД-регулятора (от 0.0 до 1.0)
        time_step: шаг времени в секундах
        """
        energy_step = (self.__power * control_signal * (time_step / 3600))
        self.__total_energy_kwh += energy_step
        heating_rate = (self.__power * control_signal) / (self.__volume * 10)
        heat_loss = (self.__current_temp - 20) * 0.01
        self.__current_temp += (heating_rate - heat_loss)
        if self.__current_temp > self.__max_temp:
            self.__current_temp = self.__max_temp
        return self.get_temperature()

    def cool(self, time_step=1):
        """Естественное остывание при выключенном питании."""
        self.heat(control_signal=0, time_step=time_step)
        return self.get_temperature()
    def __str__(self):
        return f"Печь '{self.name}' ({self.material}). Текущая T: {self.get_temperature()}°C"

    def __repr__(self):
        return (f"IndustrialFurnace(name='{self.name}', max_temp={self.__max_temp}, "
                f"volume={self.__volume}, power={self.__power}, material='{self.material}')")

    def __eq__(self, other):
        if not isinstance(other, IndustrialFurnace):
            return False
        return self.name == other.name and self.max_temp == other.max_temp

    def to_dict(self):
        """Для сохранения в JSON/CSV."""
        return {
            "timestamp": datetime.datetime.now().isoformat(),
            "name": self.name,
            "current_temp": self.get_temperature(),
            "energy_kwh": self.energy_consumption,
            "efficiency": self.efficiency_index
        }