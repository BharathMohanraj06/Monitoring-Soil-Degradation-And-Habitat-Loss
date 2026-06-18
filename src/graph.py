import numpy as np
import matplotlib.pyplot as plt

# Sample Data
years = np.array([2020, 2021, 2022, 2023, 2024])
ndvi_values = np.array([0.67, 0.60, 0.55, 0.50, 0.45])  # Example NDVI values
soil_moisture_levels = np.array([0.25, 0.28, 0.20, 0.18, 0.15])  # Example SWIR data

# Create a Bar Graph for NDVI Values
plt.figure(figsize=(12, 5))

# Bar Graph
plt.subplot(1, 2, 1)
plt.bar(years, ndvi_values, color='green', alpha=0.7)
plt.title('Average NDVI Values Across Years')
plt.xlabel('Year')
plt.ylabel('NDVI Value')
plt.ylim(0, 1)  # NDVI ranges from -1 to 1
plt.xticks(years)

# Create a Line Chart for Soil Moisture Levels
plt.subplot(1, 2, 2)
plt.plot(years, soil_moisture_levels, marker='o', color='blue', linestyle='-')
plt.title('Soil Moisture Levels Across Years')
plt.xlabel('Year')
plt.ylabel('SWIR Soil Moisture Level')
plt.ylim(0, 0.3)  # Adjust according to your soil moisture data
plt.xticks(years)

# Show the plots
plt.tight_layout()
plt.show()
