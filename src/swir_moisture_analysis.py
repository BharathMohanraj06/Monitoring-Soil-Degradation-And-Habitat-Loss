from sentinelhub import SHConfig, SentinelHubRequest, DataCollection, MimeType, CRS, BBox
import matplotlib.pyplot as plt
import numpy as np

# Initialize configuration with your client ID and secret
config = SHConfig()
config.sh_client_id = 'YOUR_CLIENT_ID'  # Your Client ID
config.sh_client_secret = 'YOUR_CLIENT_SECRET'  # Your Client Secret

# Define a bounding box for the area of interest with new coordinates
BBOX = BBox(bbox=[78.152632 - 0.02, 11.755378 - 0.02, 78.152632 + 0.02, 11.755378 + 0.02], crs=CRS.WGS84)

# Create a SentinelHubRequest to get SWIR data
request = SentinelHubRequest(
    data_folder='soil_moisture_analysis',
    evalscript="""
        //VERSION=3
        function setup() {
            return {
                input: [{
                    bands: ["B11", "B12"]  // SWIR bands
                }],
                output: {
                    bands: 2  // Output two bands
                }
            };
        }
        function evaluatePixel(sample) {
            let swir1 = sample.B11;  // SWIR band 1
            let swir2 = sample.B12;  // SWIR band 2
            return [swir1, swir2];    // Return both bands
        }
    """,
    input_data=[
        SentinelHubRequest.input_data(
            data_collection=DataCollection.SENTINEL2_L1C,
            time_interval=('2024-01-01', '2024-01-31'),  # Replace with your desired time range
            mosaicking_order='leastCC'
        )
    ],
    responses=[
        SentinelHubRequest.output_response('default', MimeType.TIFF)
    ],
    bbox=BBOX,
    size=(512, 512),
    config=config  # Use the configuration with your credentials
)

# Get the SWIR data
response = request.get_data()
swir1 = np.squeeze(response[0][0])  # SWIR band 1
swir2 = np.squeeze(response[0][1])  # SWIR band 2

# Visualize SWIR data
plt.figure(figsize=(12, 6))
plt.subplot(1, 2, 1)
plt.imshow(swir1, cmap='gray')
plt.title('SWIR Band 1 (B11)')
plt.colorbar()

plt.subplot(1, 2, 2)
plt.imshow(swir2, cmap='gray')
plt.title('SWIR Band 2 (B12)')
plt.colorbar()

plt.show()
