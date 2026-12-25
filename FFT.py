import numpy as np
import matplotlib.pyplot as plt
from scipy import fft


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


def calculate_sampling_frequency(timestamps):
    sampling_intervals = np.diff(timestamps) / 1e6

    return 1 / np.mean(sampling_intervals)


def calculate_spectrum(samples, sampling_frequency):
    sample_count = len(samples)

    coefficients = fft.rfft(samples)

    frequencies = fft.rfftfreq(
        sample_count,
        d=1 / sampling_frequency
    )

    amplitudes = 2 * np.abs(coefficients) / sample_count
    amplitudes[0] /= 2

    if sample_count % 2 == 0:
        amplitudes[-1] /= 2

    return frequencies, amplitudes


def save_spectrum(frequencies, amplitudes, filename):
    fig, ax = plt.subplots(figsize=(12, 6))

    ax.plot(frequencies, amplitudes)
    ax.set_xlabel('Frequency, Hz')
    ax.set_ylabel('Amplitude')
    ax.set_title('Amplitude Spectrum')
    ax.grid(True)

    fig.savefig(filename, dpi=300, bbox_inches='tight')
    plt.close(fig)


def main():
    timestamps, samples = load_data('data.txt')

    sampling_frequency = calculate_sampling_frequency(timestamps)

    frequencies, amplitudes = calculate_spectrum(
        samples,
        sampling_frequency
    )

    save_spectrum(frequencies, amplitudes, 'spectrum.png')


if __name__ == '__main__':
    main()
