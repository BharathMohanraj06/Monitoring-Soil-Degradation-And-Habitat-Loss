from sentinelhub import SHConfig, SentinelHubRequest, DataCollection, MimeType, CRS, BBox
import matplotlib.pyplot as plt
import numpy as np

# Initialize configuration with your client ID and secret
config = SHConfig()
config.sh_client_id = 'YOUR_CLIENT_ID'  # Your Client ID
config.sh_client_secret = 'YOUR_CLIENT_SECRET'  # Your Client Secret

# Define a bounding box for the area of interest with your coordinates
BBOX = BBox(bbox=[78.152632 - 0.02, 11.755378 - 0.02, 78.152632 + 0.02, 11.755378 + 0.02], crs=CRS.WGS84)

# Create a SentinelHubRequest to get SWIR data for two time periods
def create_swir_request(time_interval):
    return SentinelHubRequest(
        data_folder='soil_contamination_analysis',
        evalscript="""
            //VERSION=3
            function setup() {
                return {
                    input: [{
                        bands: ["B11", "B12"]  // SWIR bands
                    }],
                    output: {
                        bands: 2,  // Output two SWIR bands
                        sampleType: "FLOAT32"
                    }
                };
            }
            function evaluatePixel(sample) {
                let swir1 = sample.B11;  // SWIR band 1 (B11)
                let swir2 = sample.B12;  // SWIR band 2 (B12)
                return [swir1, swir2];    // Return both bands
            }
        """,
        input_data=[
            SentinelHubRequest.input_data(
                data_collection=DataCollection.SENTINEL2_L1C,
                time_interval=time_interval,  # Dynamic time interval
                mosaicking_order='leastCC'    # Mosaic with least cloud cover
            )
        ],
        responses=[
            SentinelHubRequest.output_response('default', MimeType.TIFF)
        ],
        bbox=BBOX,
        size=(512, 512),
        config=config
    )

# Request SWIR data for two different time periods (e.g., 2019 and 2024)
request_2019 = create_swir_request(('2019-01-01', '2019-12-31'))  # SWIR for 2019
request_2024 = create_swir_request(('2024-01-01', '2024-12-31'))  # SWIR for 2024

# Get SWIR data
response_2019 = request_2019.get_data()
response_2024 = request_2024.get_data()

swir1_2019 = np.squeeze(response_2019[0][:, :, 0])  # SWIR Band 1 for 2019
swir2_2019 = np.squeeze(response_2019[0][:, :, 1])  # SWIR Band 2 for 2019

swir1_2024 = np.squeeze(response_2024[0][:, :, 0])  # SWIR Band 1 for 2024
swir2_2024 = np.squeeze(response_2024[0][:, :, 1])  # SWIR Band 2 for 2024

# Calculate Soil Contamination (SWIR Difference)
swir1_difference = swir1_2024 - swir1_2019  # SWIR Band 1 Difference
swir2_difference = swir2_2024 - swir2_2019  # SWIR Band 2 Difference

# Visualize SWIR data and soil contamination difference
plt.figure(figsize=(18, 6))

# SWIR Band 1 for 2019
plt.subplot(2, 3, 1)
plt.imshow(swir1_2019, cmap='gray')
plt.title('SWIR Band 1 (2019)')
plt.colorbar()

# SWIR Band 1 for 2024
plt.subplot(2, 3, 2)
plt.imshow(swir1_2024, cmap='gray')
plt.title('SWIR Band 1 (2024)')
plt.colorbar()

# SWIR Band 1 Difference (Soil Contamination)
plt.subplot(2, 3, 3)
plt.imshow(swir1_difference, cmap='RdYlBu', vmin=-1, vmax=1)
plt.title('SWIR Band 1 Difference (2024 - 2019)')
plt.colorbar(label='SWIR Difference')

# SWIR Band 2 for 2019
plt.subplot(2, 3, 4)
plt.imshow(swir2_2019, cmap='gray')
plt.title('SWIR Band 2 (2019)')
plt.colorbar()

# SWIR Band 2 for 2024
plt.subplot(2, 3, 5)
plt.imshow(swir2_2024, cmap='gray')
plt.title('SWIR Band 2 (2024)')
plt.colorbar()

# SWIR Band 2 Difference (Soil Contamination)
plt.subplot(2, 3, 6)
plt.imshow(swir2_difference, cmap='RdYlBu', vmin=-1, vmax=1)
plt.title('SWIR Band 2 Difference (2024 - 2019)')
plt.colorbar(label='SWIR Difference')

plt.tight_layout()
plt.show()
