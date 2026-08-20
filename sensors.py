import time
import subprocess
from prometheus_client import start_http_server, Gauge
import re

# Определение метрик
temperature_g = Gauge('sensor_temperature', 'Temperature of sensor')

def parse_sensor_line(line):
    """
    Парсит строку вывода команды sensors и возвращает температуру процессора.
    """
    match = re.search(r'\+([0-9]+)', line)
    if match:
        return float(match.group(1))
    else:
        return None

if __name__ == '__main__':
    # Запуск HTTP сервера на порту 9099
    start_http_server(9099)
    
    while True:
        result = subprocess.run(['sensors'], capture_output=True, text=True)
        lines = result.stdout.split('\n')
        
        for line in lines:
            temp = parse_sensor_line(line)
            if temp is not None:
                temperature_g.set(temp)
                
        time.sleep(60)  # Периодичность сбора данных