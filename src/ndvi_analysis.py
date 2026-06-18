from sentinelhub import SHConfig, SentinelHubRequest, DataCollection, MimeType, CRS, BBox
import matplotlib.pyplot as plt
import numpy as np

# Initialize configuration with your client ID and secret
config = SHConfig()
config.sh_client_id = 'YOUR_CLIENT_ID'  # Your Client ID
config.sh_client_secret = 'YOUR_CLIENT_SECRET'  # Your Client Secret

# Define the bounding box for the area of interest using the given coordinates
BBOX = BBox(bbox=[78.152632 - 0.02, 11.755378 - 0.02, 78.152632 + 0.02, 11.755378 + 0.02], crs=CRS.WGS84)

# Create a SentinelHubRequest to get NDVI data for two time periods
def create_ndvi_request(time_interval):
    return SentinelHubRequest(
        data_folder='habitat_loss_analysis',
        evalscript="""
            //VERSION=3
            function setup() {
                return {
                    input: [{
                        bands: ["B04", "B08"]  // Red and NIR bands for NDVI calculation
                    }],
                    output: {
                        bands: 1,  // Output one band for NDVI
                        sampleType: "FLOAT32"
                    }
                };
            }
            function evaluatePixel(sample) {
                let ndvi = (sample.B08 - sample.B04) / (sample.B08 + sample.B04);  // NDVI formula
                return [ndvi];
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

# Request NDVI data for two different time periods (e.g., 2019 and 2024)
request_2019 = create_ndvi_request(('2019-01-01', '2019-12-31'))  # NDVI for 2019
request_2024 = create_ndvi_request(('2024-01-01', '2024-12-31'))  # NDVI for 2024

# Get NDVI data
response_2019 = request_2019.get_data()
response_2024 = request_2024.get_data()

ndvi_2019 = np.squeeze(response_2019[0])  # NDVI for 2019
ndvi_2024 = np.squeeze(response_2024[0])  # NDVI for 2024

# Calculate Habitat Loss (NDVI Difference)
ndvi_difference = ndvi_2024 - ndvi_2019

# Visualize NDVI data and habitat loss
plt.figure(figsize=(18, 6))

# NDVI for 2019
plt.subplot(1, 3, 1)
plt.imshow(ndvi_2019, cmap='RdYlGn', vmin=-1, vmax=1)
plt.title('NDVI 2019')
plt.colorbar(label='NDVI')

# NDVI for 2024
plt.subplot(1, 3, 2)
plt.imshow(ndvi_2024, cmap='RdYlGn', vmin=-1, vmax=1)
plt.title('NDVI 2024')
plt.colorbar(label='NDVI')

# NDVI Difference (Habitat Loss)
plt.subplot(1, 3, 3)
plt.imshow(ndvi_difference, cmap='RdYlBu', vmin=-1, vmax=1)
plt.title('NDVI Difference (2024 - 2019)')
plt.colorbar(label='NDVI Difference')

plt.tight_layout()
plt.show()
