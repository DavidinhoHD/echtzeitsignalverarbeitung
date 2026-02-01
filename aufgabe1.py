"""
Aufgabe 1: Finden der lokalen Maxima einer Funktion ("Peaks")
"""
import numpy as np
import matplotlib.pyplot as plt

def getPeakIdxs1(data: np.ndarray, threshold: float = 0.0) -> np.ndarray:
    """
    Findet lokale Maxima (Peaks) in einem 1D-Array.
    Args:
        data: 1D numpy Array mit den Datenpunkten
        threshold: Schwellenwert - Peaks unter diesem Wert werden ignoriert
    Returns:
        np.ndarray: Array mit den Indizes der gefundenen Peaks
    """
    if len(data) < 3:
        return np.array([])

    peak_indices = []
    for i in range(1, len(data) - 1):
        if data[i] > data[i - 1] and data[i] > data[i + 1]:
            if data[i] >= threshold:
                peak_indices.append(i)

    return np.array(peak_indices)


# Test mit Zufallssequenz
if __name__ == "__main__":
    # Erzeuge Testsignal
    np.random.seed(42)
    x = np.linspace(0, 4 * np.pi, 200)
    signal = np.sin(x) * 2 + np.sin(3 * x) * 0.5 + np.random.normal(0, 0.3, 200)

    # Finde Peaks ohne und mit Threshold
    peaks_all = getPeakIdxs1(signal)
    threshold = 1.0
    peaks_thresh = getPeakIdxs1(signal, threshold)

    print(f"Peaks ohne Threshold: {len(peaks_all)}")
    print(f"Peaks mit Threshold={threshold}: {len(peaks_thresh)}")

    # Plot
    plt.figure(figsize=(10, 4))
    plt.plot(signal, 'b-', label='Signal')
    plt.plot(peaks_thresh, signal[peaks_thresh], 'ro', label='Peaks')
    plt.axhline(y=threshold, color='g', linestyle='--', label=f'Threshold={threshold}')
    plt.legend()
    plt.grid(True)
    plt.title("Peak-Erkennung")
    plt.show()
