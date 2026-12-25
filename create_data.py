import serial

def write_new_file(lst):
    file = open('data.txt', 'w')
    file.write("\n".join(lst))
    file.close()

array = []

signal = serial.Serial(
    port='/dev/ttyACM0',
    baudrate=115200,
    timeout=1
)

signal.reset_input_buffer()
signal.write(b'START\n')

while len(array) < 1024:

    data = signal.readline()

    if data:
        value = data.decode().strip()

        if ";" in value:
            array.append(value)

write_new_file(array)

signal.close()
