"""Generate publication-quality sensor data visualizations.

This script creates synthetic temperature sensor data using NumPy
and produces scatter, histogram, and box plot visualizations saved
as PNG files.

Usage
-----
    python generate_plots.py
"""
# Create a function generate_data(seed) that returns sensor_a, sensor_b,
# and timestamps arrays with the same parameters as in the notebook.
# Use NumPy-style docstring with Parameters and Returns sections.
import numpy as np
import matplotlib.pyplot as plt

def generate_data(seed):
    """
    Generate synthetic temperature readings for two sensors with matching timestamps.

    Parameters
    ----------
    seed : int
        Seed value for NumPy's default random number generator.

    Returns
    -------
    sensor_a : numpy.ndarray
        Array of 200 simulated temperature readings for Sensor A with mean 25°C and
        standard deviation 3°C.
    sensor_b : numpy.ndarray
        Array of 200 simulated temperature readings for Sensor B with mean 27°C and
        standard deviation 4.5°C.
    timestamps : numpy.ndarray
        Array of 200 timestamps uniformly sampled from 0 to 10 seconds.
    """
    rng = np.random.default_rng(seed)
    timestamps = rng.uniform(0, 10, 200)
    sensor_a = rng.normal(25, 3, 200)
    sensor_b = rng.normal(27, 4.5, 200)
    return sensor_a, sensor_b, timestamps
# Create plot_scatter(sensor_a, sensor_b, timestamps, ax) that draws
# the scatter plot from the notebook onto the given Axes object.
# NumPy-style docstring. Modifies ax in place, returns None.
def plot_scatter(sensor_a, sensor_b, timestamps, ax):
    """
    Draw a scatter plot of two sensor temperature series against timestamps.

    Parameters
    ----------
    sensor_a : array-like
        Sensor A temperature readings.
    sensor_b : array-like
        Sensor B temperature readings.
    timestamps : array-like
        Timestamps in seconds for each reading.
    ax : matplotlib.axes.Axes
        Axes object to draw the scatter plot on.

    Returns
    -------
    None
    """
    ax.scatter(timestamps, sensor_a, color='blue', label='Sensor A', alpha=0.7)
    ax.scatter(timestamps, sensor_b, color='orange', label='Sensor B', alpha=0.7)
    ax.set_xlabel('Time (s)')
    ax.set_ylabel('Temperature (°C)')
    ax.set_title('Sensor Temperature Readings vs Time')
    ax.legend()
    ax.grid(True)

def plot_histogram(sensor_a, sensor_b, ax):
    """
    Draw overlaid histograms of two sensor temperature distributions.

    Parameters
    ----------
    sensor_a : array-like
        Sensor A temperature readings.
    sensor_b : array-like
        Sensor B temperature readings.
    ax : matplotlib.axes.Axes
        Axes object to draw the histograms on.

    Returns
    -------
    None
    """
    bins = 30
    ax.hist(sensor_a, bins=bins, alpha=0.5, color='blue', label='Sensor A')
    ax.hist(sensor_b, bins=bins, alpha=0.5, color='orange', label='Sensor B')
    ax.axvline(np.mean(sensor_a), color='blue', linestyle='--', linewidth=1.5, label='Sensor A mean')
    ax.axvline(np.mean(sensor_b), color='orange', linestyle='--', linewidth=1.5, label='Sensor B mean')
    ax.set_xlabel('Temperature (°C)')
    ax.set_ylabel('Count')
    ax.set_title('Histogram of Sensor Temperature Distributions')
    ax.legend()
    ax.grid(True)
# Create main() that generates data, creates a 1x3 subplot figure,
# calls each plot function, adjusts layout, and saves as sensor_analysis.png
# at 150 DPI with tight bounding box.


def plot_boxplot(sensor_a, sensor_b, ax):
    """
    Draw a side-by-side box plot comparing two sensor temperature distributions.

    Parameters
    ----------
    sensor_a : array-like
        Sensor A temperature readings.
    sensor_b : array-like
        Sensor B temperature readings.
    ax : matplotlib.axes.Axes
        Axes object to draw the box plot on.

    Returns
    -------
    None
    """
    ax.boxplot([sensor_a, sensor_b], tick_labels=['Sensor A', 'Sensor B'])
    overall_mean = np.mean(np.hstack([sensor_a, sensor_b]))
    ax.axhline(overall_mean, color='gray', linestyle='--', linewidth=1.5, label='Overall mean')
    ax.set_xlabel('Sensor')
    ax.set_ylabel('Temperature (deg C)')
    ax.set_title('Box Plot of Sensor Temperature Distributions')
    ax.legend()
    ax.grid(True, axis='y', linestyle='--', alpha=0.5)

def main():
    """
    Generate synthetic sensor data, create a 1x3 subplot figure, and save the result.

    Returns
    -------
    None
    """
    sensor_a, sensor_b, timestamps = generate_data(1234)

    fig, axes = plt.subplots(1, 3, figsize=(18, 5))
    plot_scatter(sensor_a, sensor_b, timestamps, axes[0])
    plot_histogram(sensor_a, sensor_b, axes[1])
    plot_boxplot(sensor_a, sensor_b, axes[2])

    fig.tight_layout()
    fig.savefig('sensor_analysis.png', dpi=150, bbox_inches='tight')

if __name__ == '__main__':
    main()
