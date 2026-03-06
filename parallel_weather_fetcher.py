# parallel_weather_fetcher.py

import threading
import time
import random
cities = ["Kathmandu", "Pokhara", "Biratnagar", "Nepalgunj", "Dhangadhi"]

results = []
lock = threading.Lock()
def fetch_weather(city):
    time.sleep(random.uniform(0.5, 1.5))

    weather = {
        "city": city,
        "temperature": random.randint(15, 30),
        "humidity": random.randint(40, 80)
    }

    with lock:
        results.append(weather)
def main():
    threads = []
    start_time = time.time()
    for city in cities:
        t = threading.Thread(target=fetch_weather, args=(city,))
        threads.append(t)
        t.start()
    for t in threads:
        t.join()

    end_time = time.time()
    print("\n=== Weather Data (Parallel Fetch) ===\n")
    for data in results:
        print(f"{data['city']}: {data['temperature']}°C, "
              f"Humidity: {data['humidity']}%")

    print(f"\nParallel fetch time: {end_time - start_time:.2f} seconds")


if __name__ == "__main__":
    main()