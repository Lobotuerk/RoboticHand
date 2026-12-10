import socket
import serial
import time

#drawing things
import matplotlib.pyplot as plt
import numpy as np
import collections

tolerance = 5

def clean(value, index):
    array = np.asarray(list(fingers[index]))
    mean = np.mean(array)
    if abs(value - mean) < tolerance:
        return value
    return fingers[index][-1]


queu_lenght = 30
fingers = []
fingers.append(collections.deque(maxlen=queu_lenght))
fingers.append(collections.deque(maxlen=queu_lenght))
fingers.append(collections.deque(maxlen=queu_lenght))
fingers.append(collections.deque(maxlen=queu_lenght))
fingers.append(collections.deque(maxlen=queu_lenght))

host = 'localhost'
port = 10005
backlog = 5
size = 1024

com_port = "COM7"
max_v = [-9,-9,-9,-9,-9]
min_v = [9999,9999,9999,9999,9999]

def atoi(x):
    return int(x)

try:
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.bind((host,port))
    s.listen(backlog)
    ser = serial.Serial(com_port, '115200')
except Exception as e:
    print(e)

try:
    client, address = s.accept()
    print("Client connected.")
    client.send("0,0,0,0,0".encode())
    plt.ion()
    fig = plt.figure()
    axes = [fig.add_subplot(510 + i) for i in range(1, 6)]
    [(ax.set_ylim([0, 1024])) for ax in axes]
    graphs = [ax.plot(list(np.zeros(queu_lenght)))[0] for ax in axes]
    # time.sleep(5)
    while True:
        client.recv(size).decode("UTF-8")

        ser.write(b'READ_VALUES\n')
        values = list(map(atoi, ser.readline().decode().split(',')))
        for n in range(len(values)):
            if len(fingers[n]) < queu_lenght:
                fingers[n].append(values[n])
                continue
            fingers[n].append(values[n])
            graphs[n].set_ydata(list(fingers[n]))
            values[n] = clean(values[n], n)

            if values[n] > max_v[n]:
                max_v[n] = values[n]
            if values[n] < min_v[n]:
                min_v[n] = values[n]
            if (max_v[n] - min_v[n] != 0):
                values[n] = min(max(int((values[n] - min_v[n]) * 100 / (max_v[n] - min_v[n])),0),100)
            else:
                values[n] = 0
        fig.canvas.draw()
        fig.canvas.flush_events()
        values = f'{str(values[0])},{str(values[1])},{str(values[2])},{str(values[3])},{str(values[4])},'
        # print(values)
        client.send(values.encode())
        time.sleep(0.001)

except Exception as e:
    print(e)