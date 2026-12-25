import matplotlib.pyplot as plt
import numpy as np 


def load_data(filename):
    timestamps = []
    samples = []

    with open(filename, 'r') as file:
        for line in file:
            parts = line.strip().split(';')

            if len(parts) != 2:
                continue

            samples.append(float(parts[0]))
            timestamps.append(float(parts[1]))

    return np.array(timestamps), np.array(samples)

def save_signal_plot(time_values, samples_values, filename):
    fig, ax = plt.subplots(figsize=(12, 6))
    ax.plot(time_values, samples_values)
    ax.set_xlabel('Time, sec')
    ax.set_ylabel('Samples')
    ax.set_title('Signal changes')
    ax.grid(True)
    fig.savefig(filename, dpi=300, bbox_inches='tight')
    plt.close(fig)

def main():
    timestamps, samples = load_data('data.txt')
    time_sec = timestamps / 1000
    save_signal_plot(time_sec, samples, 'signal_plot.png')

if __name__ == '__main__':
    main()
