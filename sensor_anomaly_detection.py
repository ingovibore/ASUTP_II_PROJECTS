import time
sensor_data_temperature = [36.5, 36.7, 36.6, 36.4, 36.8, 89.5, 36.6, 36.37, 36.5, 95.2, 36.8, 36.6, 36.9, 42.0, 48.5, 56.2, 65.0, 78.4, 91]
sensor_target = [0, 0, 0, 0, 0, 0.1, 0, 0, 0, 0.1, 0, 0, 0, 0.1, 0.3, 0.5, 0.7, 0.9, 1]

prognoz = 0

lr_p = 0.001
e_learn = 0 
Kp = 0
G_koef = 0.001
Ustavka = 36.6

for i in range(100):
    for k in range(1, len(sensor_data_temperature)): 
        dt = sensor_data_temperature[k] - sensor_data_temperature[k-1]
        prognoz = abs((Ustavka - sensor_data_temperature[k]) * Kp * 1/(1 + dt ** 2 * G_koef))
        e_learn = sensor_target[k] - prognoz
        Kp = Kp + e_learn * lr_p
        print("Ошибка", e_learn)
        print("Коэффициент", Kp)

t_prev = float(input())

while True:
    t_current = float(input())
    dt = t_current - t_prev
    prognoz = abs((Ustavka - t_current) * Kp * 1/(1 + dt ** 2 * G_koef))
    t_prev = t_current
    print(f"{prognoz:.2f}")
    if prognoz > 1: 
        print("Авария!")