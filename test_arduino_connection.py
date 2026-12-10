import serial
from numpy import interp
import time
# interp(256,[1,512],[5,10])

port = "COM3"

max = [float('-inf'), float('-inf'), float('-inf'), float('-inf'), float('-inf')]
min = [float('inf'), float('inf'), float('inf'), float('inf'), float('inf')]
ser = serial.Serial(port, '115200')
time.sleep(3)


def atoi(x):
    return int(x)


while True:
    ser.write(b'READ_VALUES\n')
    values = list(map(atoi, ser.readline().decode().split(',')))
    for n in range(len(values)):
        if values[n] > max[n]:
            max[n] = values[n]
        if values[n] < min[n]:
            min[n] = values[n]
        values[n] = interp(values[n], [min[n],max[n]], [0,100])