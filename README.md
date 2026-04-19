<!-- Create a README.md with these sections:
     1. Project title and one-sentence description
     2. Installation (activate ece105 conda env, pip install numpy matplotlib)
     3. Usage (python generate_plots.py)
     4. Example output (describe the three plots briefly)
     5. AI tools used and disclosure -->
# Sensor Data Visualization

A Python script to generate synthetic temperature sensor data and produce publication-quality scatter, histogram, and box plot visualizations.

## Installation

1. Activate the `ece105` Conda environment:
or, if using Mamba:

2. Install required dependencies (NumPy and Matplotlib) if not already installed:
or

## Usage

Run the script from the project directory:

## Example Output

The script generates a file named `sensor_analysis.png` containing three plots in a single row:
- **Scatter Plot:** Shows temperature readings from Sensor A and Sensor B versus time (0–10 seconds), with each sensor in a different color.
- **Histogram:** Overlaid histograms of both sensors' temperature distributions, with vertical dashed lines indicating each sensor's mean.
- **Box Plot:** Side-by-side box plots comparing the temperature distributions of Sensor A and Sensor B, with a horizontal dashed line for the overall mean.

## AI tools used and disclosure

*Placeholder: Please describe any AI tools or assistance used in the creation of this project.*