class TemperatureController:

    def __init__(self, furnace, kp=1.0, ki=0.1, kd=0.05):
        self.furnace = furnace  
        self.kp = kp
        self.ki = ki
        self.kd = kd
        
        self.setpoint = 0
        self.last_error = 0
        self.integral = 0
        self.output_power = 0

    @property
    def error(self):

        return self.setpoint - self.furnace.get_temperature()
    
    def set_point(self, temperature):
        if temperature > self.furnace.max_temp:
            raise ValueError(f"Температура {temperature}°C больше максимальной {self.furnace.max_temp}°C")
        if temperature < 0:
            raise ValueError("Температура не может быть отрицательной")
        
        self.setpoint = temperature
        self.last_error = 0
        self.integral = 0

    def calculate(self):
        err = self.error
        
        p_term = self.kp * err
        
 
        self.integral += err
        i_term = self.ki * self.integral
        
        d_term = self.kd * (err - self.last_error)
        
        output = p_term + i_term + d_term
        
   
        if output > 1.0:
            output = 1.0
            self.integral -= err  
        elif output < 0.0:
            output = 0.0
            self.integral -= err  
            
        self.output_power = output
        self.last_error = err
        
        return self.output_power

    def regulate(self, time_step = 10):
        power = self.calculate()
        self.furnace.heat(control_signal=power, time_step=10)
        return power

    def __str__(self):
        return (f"TemperatureController(setpoint={self.setpoint}°C, "
                f"current={self.furnace.get_temperature()}°C, power={self.output_power*100:.1f}%)")

    def __repr__(self):
        return f"TemperatureController(furnace={self.furnace.name})"