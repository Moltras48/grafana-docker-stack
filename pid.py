from prometheus_client import start_http_server, Gauge
import subprocess
import sys

# Метрика для количества процессов
process_count = Gauge('process_count', 'Количество активных процессов')

def collect_process_info():
    try:
        output = subprocess.check_output(['ps', 'aux']).decode()
        # Простая обработка вывода, чтобы получить количество строк (процессов)
        process_count.set(len(output.split('\n')) - 1)  # Минус 1, потому что последняя строка - заголовок
    except Exception as e:
        print(f"Ошибка при сборе данных о процессах: {e}")
        process_count.set(0)

if __name__ == '__main__':
    # Запуск HTTP сервера на порту 8000
    start_http_server(8000)
    
    while True:
        collect_process_info()