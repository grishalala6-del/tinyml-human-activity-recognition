# TinyML Human Activity Recognition - Complete Code Explanation

## Project Overview
This project implements a complete TinyML (Tiny Machine Learning) pipeline for human activity recognition using accelerometer data from an Arduino Nicla Vision board. The system can classify 5 different activities: jogging, jumping, sitting, walking, and wrist curl.

---

## File 1: `converted_model.py`

### Purpose
This file contains the machine learning model converted from scikit-learn Random Forest to pure Python code using m2cgen (Model to Code Generator). This conversion is essential for TinyML deployment as it eliminates dependencies on heavy ML libraries.

### Line-by-Line Explanation

```python
def score(input):
```
**Concept**: Function definition for the converted Random Forest model
**Why**: Creates a standalone function that can run on microcontrollers without scikit-learn
**Input**: `input` - a list/array of 3 accelerometer values [ax, ay, az]
**Output**: Returns probability array for 5 activity classes

```python
    if input[1] <= -0.6303099989891052:
```
**Concept**: First decision tree node checking ay (y-axis acceleration)
**Why**: Random Forest uses decision trees that split data based on feature thresholds
**Logic**: If y-acceleration is less than -0.63, follow this branch
**Reasoning**: Negative y-acceleration might indicate specific orientations/movements

```python
        if input[1] <= -0.731995016336441:
```
**Concept**: Nested decision tree node for further refinement
**Why**: Decision trees create hierarchical splits for better classification
**Logic**: Further subdivides the previous condition with a more negative threshold

```python
            if input[0] <= -0.7437744736671448:
```
**Concept**: Checks ax (x-axis acceleration) within the nested condition
**Why**: Multi-dimensional feature space requires checking multiple axes
**Logic**: Combines x and y acceleration patterns for activity discrimination

```python
                if input[1] <= -0.8335570096969604:
```
**Concept**: Even deeper tree traversal for precise classification
**Why**: Complex activities require multiple decision boundaries
**Logic**: Very negative y-acceleration suggests specific activity patterns

```python
                    if input[2] <= -0.28143299371004105:
```
**Concept**: Checks az (z-axis acceleration) for final classification
**Why**: 3D accelerometer data provides complete motion signature
**Logic**: Z-axis helps distinguish between similar x-y patterns

```python
                        var0 = [1.0, 0.0, 0.0, 0.0, 0.0]
```
**Concept**: Probability vector for activity classes
**Why**: Random Forest outputs class probabilities, not just predictions
**Meaning**: [jogging=100%, jumping=0%, sitting=0%, walking=0%, wrist_curl=0%]
**Logic**: This specific sensor pattern strongly indicates jogging

```python
                    else:
                        var0 = [0.0, 0.9375, 0.0, 0.0625, 0.0]
```
**Concept**: Alternative probability distribution
**Why**: Different sensor patterns lead to different class probabilities
**Meaning**: [jogging=0%, jumping=93.75%, sitting=0%, walking=6.25%, wrist_curl=0%]
**Logic**: This pattern mostly indicates jumping with slight walking probability

**Note**: The remaining nested if-else statements follow the same pattern, representing different paths through the Random Forest decision trees. Each path ends with a probability vector `var0` that represents the model's confidence in each activity class.

```python
    return var0
```
**Concept**: Returns the final probability vector
**Why**: Allows the calling code to interpret predictions and confidence levels
**Usage**: The calling code will find the maximum probability to determine the predicted activity

---

## File 2: `deployment_params.json`

### Purpose
Configuration file containing all preprocessing parameters and metadata needed for deployment. This ensures consistency between training and inference phases.

### Line-by-Line Explanation

```json
{
```
**Concept**: JSON object start
**Why**: JSON provides structured, readable configuration format

```json
  "feature_cols": [
    "ax",
    "ay", 
    "az"
  ],
```
**Concept**: List of input features used by the model
**Why**: Documents which sensor readings are required for inference
**Importance**: Only accelerometer data is used (not gyroscope) for TinyML efficiency
**Usage**: Tells deployment code which data columns to extract

```json
  "activity_mapping": {
    "0": "jogging",
    "1": "jumping", 
    "2": "sitting",
    "3": "walking",
    "4": "wrist curl"
  },
```
**Concept**: Maps numerical class indices to human-readable activity names
**Why**: Model outputs numbers, but users need meaningful labels
**Usage**: Convert model output index to activity name for display/logging

```json
  "scaler_mean": [
    -0.7159443989777509,
    0.018886094107035484,
    0.037920380102893024
  ],
```
**Concept**: Mean values used for feature standardization during training
**Why**: StandardScaler requires these values to normalize new data consistently
**Order**: [ax_mean, ay_mean, az_mean]
**Formula**: normalized_value = (raw_value - mean) / scale

```json
  "scaler_scale": [
    0.6930685982661238,
    0.5862281532799223,
    0.49724488798529964
  ],
```
**Concept**: Scale values (standard deviations) for feature standardization
**Why**: Ensures new sensor data is normalized the same way as training data
**Order**: [ax_scale, ay_scale, az_scale]
**Critical**: Without proper scaling, model predictions will be incorrect

```json
  "model_accuracy": 0.8735593786537498
```
**Concept**: Model's accuracy on test data
**Why**: Provides performance baseline for deployment validation
**Usage**: Can be used to set confidence thresholds or alert if performance degrades

---

## File 3: `main.py`

### Purpose
Main deployment script for Arduino Nicla Vision. Handles WiFi connection, sensor reading, model inference, and real-time activity classification with LED feedback.

### Line-by-Line Explanation

```python
# TinyML Human Activity Recognition - Multiclass Classification
# Main deployment file for Arduino Nicla Vision
# Author: TinyML HAR Assignment
```
**Concept**: File header with project description
**Why**: Documents the purpose and target hardware platform

```python
import network, time, socket
from machine import Pin, SPI, LED
from lsm6dsox import LSM6DSOX
```
**Concept**: Import statements for MicroPython libraries
**Why**: Each import serves a specific hardware/networking function:
- `network`: WiFi connectivity for data streaming
- `time`: Timing control and delays
- `socket`: UDP communication with PC
- `Pin, SPI, LED`: Hardware interfaces for sensors and indicators
- `lsm6dsox`: Driver for the IMU sensor on Nicla Vision

```python
# ---------------- CONFIGURATION ----------------
SSID = "Gl"          # WiFi network name
KEY = "12345678"     # WiFi password
PC_IP = "10.214.26.251"  # PC IP for data streaming
PORT = 5005
```
**Concept**: Network configuration constants
**Why**: Centralizes network settings for easy modification
**Security Note**: In production, credentials should be stored securely
**Usage**: Enables wireless data streaming for monitoring/debugging

```python
# ---------------- WIFI INITIALIZATION ----------------
wlan = network.WLAN(network.STA_IF)
wlan.active(True)
wlan.connect(SSID, KEY)
```
**Concept**: WiFi setup in station mode
**Why**: Enables wireless connectivity for data transmission
**`STA_IF`**: Station interface (client mode, not access point)
**`active(True)`**: Enables the WiFi interface
**`connect()`**: Initiates connection to specified network

```python
# LED setup
red_led = LED("LED_RED")
green_led = LED("LED_GREEN") 
blue_led = LED("LED_BLUE")
```
**Concept**: Initialize RGB LED objects
**Why**: Provides visual feedback for system status and activity classification
**Hardware**: Nicla Vision has built-in RGB LED for user feedback

```python
# Connection timeout
timeout = 20
while not wlan.isconnected() and timeout > 0:
    print("Connecting to WiFi...")
    time.sleep(1)
    timeout -= 1
```
**Concept**: WiFi connection with timeout mechanism
**Why**: Prevents infinite waiting if WiFi is unavailable
**Logic**: Waits up to 20 seconds for connection, checking every second
**Robustness**: Ensures system doesn't hang on network issues

```python
# Check connection status
if not wlan.isconnected():
    print("❌ WiFi Connection Failed")
    red_led.on()
    while True:
        pass
```
**Concept**: Connection failure handling
**Why**: Provides clear indication of network problems
**Red LED**: Visual indicator of connection failure
**Infinite loop**: Stops execution if WiFi is required but unavailable

```python
else:
    print("✅ WiFi Connected Successfully")
    print(f"IP Address: {wlan.ifconfig()[0]}")
    green_led.on()
    time.sleep(1)
    green_led.off()
```
**Concept**: Connection success handling
**Why**: Confirms successful network setup
**`ifconfig()[0]`**: Gets assigned IP address
**Green LED flash**: Visual confirmation of successful connection

```python
# ---------------- SOCKET SETUP ----------------
client = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
```
**Concept**: UDP socket creation for data streaming
**Why**: Enables real-time data transmission to PC for monitoring
**UDP**: Chosen over TCP for lower latency and simpler implementation
**Usage**: Streams sensor data and predictions to PC

```python
# ---------------- CONVERTED MODEL (m2cgen) ----------------
def score(input):
    """
    Converted Random Forest model using m2cgen
    Input: [ax, ay, az] - 3D accelerometer data
    Output: [prob_class0, prob_class1, prob_class2, prob_class3, prob_class4]
    """
```
**Concept**: Model function definition with documentation
**Why**: Embeds the trained ML model directly in the deployment code
**Input format**: 3-element list of accelerometer readings
**Output format**: 5-element probability array for each activity class

*[The actual model code is identical to converted_model.py - see above for detailed explanation]*

```python
# ---------------- ACTIVITY MAPPING ----------------
activities = ["jogging", "jumping", "sitting", "walking", "wrist_curl"]
```
**Concept**: Activity labels corresponding to model output indices
**Why**: Converts numerical predictions to human-readable activity names
**Order**: Must match the training data label encoding order

```python
# ---------------- LED ACTIVITY INDICATORS ----------------
def show_activity_led(activity_idx):
    """Display activity using LED colors"""
    # Turn off all LEDs
    red_led.off()
    green_led.off()
    blue_led.off()
```
**Concept**: Function to display activity via LED colors
**Why**: Provides immediate visual feedback of classified activity
**Reset**: Turns off all LEDs first to ensure clean state

```python
    # Activity-specific LED patterns
    if activity_idx == 0:    # jogging - Red
        red_led.on()
    elif activity_idx == 1:  # jumping - Green  
        green_led.on()
    elif activity_idx == 2:  # sitting - Blue
        blue_led.on()
    elif activity_idx == 3:  # walking - Yellow (Red + Green)
        red_led.on()
        green_led.on()
    elif activity_idx == 4:  # wrist_curl - Magenta (Red + Blue)
        red_led.on()
        blue_led.on()
```
**Concept**: Activity-to-color mapping
**Why**: Each activity gets a unique visual representation
**Color choices**: 
- Single colors for simple activities
- Mixed colors for complex activities
**User experience**: Immediate visual feedback without needing display

```python
# ---------------- IMU SENSOR SETUP ----------------
spi = SPI(5)
cs = Pin("PF6", Pin.OUT_PP, Pin.PULL_UP)
lsm = LSM6DSOX(spi, cs)
```
**Concept**: IMU sensor initialization
**Why**: Sets up communication with the accelerometer/gyroscope
**SPI(5)**: Uses SPI bus 5 for sensor communication
**CS pin**: Chip select pin for SPI communication
**LSM6DSOX**: 6-axis IMU sensor on Nicla Vision

```python
print("🚀 TinyML Human Activity Recognition Started!")
print("Activities: 🔴Jogging 🟢Jumping 🔵Sitting 🟡Walking 🟣WristCurl")
print("Running multiclass inference at 10Hz...")
```
**Concept**: System startup messages
**Why**: Provides user feedback about system status and capabilities
**10Hz**: Inference frequency (10 predictions per second)

```python
# ---------------- MAIN INFERENCE LOOP ----------------
while True:
    try:
```
**Concept**: Main execution loop with error handling
**Why**: Continuous operation for real-time activity recognition
**Error handling**: Prevents crashes from sensor or network issues

```python
        # Read accelerometer data
        accel = lsm.accel()
        ax, ay, az = accel[0], accel[1], accel[2]
```
**Concept**: Sensor data acquisition
**Why**: Gets current accelerometer readings for classification
**3-axis data**: X, Y, Z acceleration values in g-force units

```python
        # Prepare input features (no scaling needed - model handles raw data)
        features = [ax, ay, az]
```
**Concept**: Feature preparation for model input
**Why**: Formats sensor data for the ML model
**Note**: Comment indicates model was trained on raw data (no preprocessing needed)

```python
        # Run TinyML inference
        prediction_probs = score(features)
```
**Concept**: Execute machine learning inference
**Why**: Classifies current sensor pattern into activity probabilities
**TinyML**: Runs locally on microcontroller without cloud connectivity

```python
        # Get predicted class
        max_prob = max(prediction_probs)
        predicted_idx = prediction_probs.index(max_prob)
        predicted_activity = activities[predicted_idx]
```
**Concept**: Extract prediction from probability array
**Why**: Converts probability distribution to single activity prediction
**Logic**: Finds highest probability class as the prediction
**Confidence**: `max_prob` indicates model confidence in prediction

```python
        # Display result on LEDs
        show_activity_led(predicted_idx)
```
**Concept**: Visual feedback of prediction
**Why**: Provides immediate user feedback without requiring display or PC connection

```python
        # Stream data to PC (optional monitoring)
        timestamp = time.ticks_ms()
        data_packet = f"{timestamp},{ax:.4f},{ay:.4f},{az:.4f},{predicted_activity},{max_prob:.3f}"
```
**Concept**: Prepare data for network transmission
**Why**: Enables remote monitoring and data logging
**Format**: CSV-like string with timestamp, sensor data, prediction, and confidence
**Precision**: Limited decimal places to reduce packet size

```python
        try:
            client.sendto(data_packet.encode(), (PC_IP, PORT))
        except:
            pass  # Continue inference even if PC unavailable
```
**Concept**: Network transmission with error tolerance
**Why**: Streams data for monitoring but doesn't stop inference if network fails
**Robustness**: System continues working even without PC connection
**UDP**: Fire-and-forget protocol suitable for real-time streaming

```python
        # Console output
        print(f"Activity: {predicted_activity} (confidence: {max_prob:.3f})")
```
**Concept**: Debug output to console
**Why**: Provides text-based feedback for development and debugging

```python
        # Inference frequency: 10Hz
        time.sleep_ms(100)
```
**Concept**: Control inference frequency
**Why**: Limits processing rate to 10Hz (100ms intervals)
**Balance**: Fast enough for real-time response, slow enough to avoid overwhelming the system

```python
    except Exception as e:
        print(f"Error in inference loop: {e}")
        # Error indication
        red_led.on()
        time.sleep(0.5)
        red_led.off()
        time.sleep(0.5)
```
**Concept**: Error handling and indication
**Why**: Gracefully handles unexpected errors without crashing
**Visual feedback**: Red LED blink indicates error condition
**Recovery**: Continues operation after error indication

---

## File 4: `predict_binary.py`

### Purpose
PC-side script that receives sensor data from Nicla Vision via UDP and performs real-time activity classification. Used for testing and monitoring the deployed system.

### Line-by-Line Explanation

```python
import socket
import csv
import os
from datetime import datetime
import time
```
**Concept**: Import required libraries for networking and data handling
**Why**: Each library serves a specific purpose:
- `socket`: UDP communication with Nicla Vision
- `csv`: Data logging capabilities (commented out)
- `os`: File system operations
- `datetime`: Timestamp generation
- `time`: Timing control

```python
# -----------------------------
# CONFIG
# -----------------------------
UDP_IP = "0.0.0.0"
UDP_PORT = 5005
DATA_DIR = "imu_data"
# -----------------------------
```
**Concept**: Configuration section with network parameters
**Why**: Centralizes settings for easy modification
**`0.0.0.0`**: Listen on all network interfaces
**Port 5005**: Must match the port used in main.py

```python
# os.makedirs(DATA_DIR, exist_ok=True)
# activity = input("Enter activity label (e.g., walk, sit, swing): ")
# filename = f"{activity}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
# filepath = os.path.join(DATA_DIR, filename)
```
**Concept**: Commented-out data logging setup
**Why**: Originally designed for data collection, now used for real-time monitoring
**File naming**: Includes activity and timestamp for organization

```python
sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.bind((UDP_IP, UDP_PORT))
```
**Concept**: UDP socket setup for receiving data
**Why**: Creates server socket to receive data from Nicla Vision
**UDP**: Matches the protocol used by the Nicla Vision

```python
print(f"Listening on UDP port {UDP_PORT}")
# print(f"Saving to {filepath}")
```
**Concept**: Status messages for user feedback
**Why**: Confirms the script is ready to receive data

```python
# f = open(filepath, "w", newline="")
# writer = csv.writer(f)
print(["timestamp", "ax", "ay", "az", "gx", "gy", "gz", "predicted activity"])
# writer.writerow(["timestamp", "ax", "ay", "az", "gx", "gy", "gz", "activity"])
```
**Concept**: Data format definition (commented CSV setup)
**Why**: Shows expected data structure for received packets
**Headers**: Timestamp, 3-axis accelerometer, 3-axis gyroscope, activity

```python
duration_seconds = 1
# print('recording will start in 5 seconds')
for i in range(5):
    time.sleep(1)
start_time = time.time() 
# print('recording start')
```
**Concept**: Timing setup (mostly commented out)
**Why**: Originally for timed data collection sessions
**Current use**: Minimal delay before starting reception

```python
def score(input):
    # [Same decision tree code as in converted_model.py]
```
**Concept**: Embedded copy of the converted ML model
**Why**: Allows PC-side inference for comparison or backup processing
**Redundancy**: Same model runs on both Nicla Vision and PC

```python
activity_map = {0: "jogging", 1: "jumping", 2: "sitting", 3: "walking", 4: "wrist curl"}
```
**Concept**: Activity index to name mapping
**Why**: Converts numerical model outputs to readable activity names
**Consistency**: Must match the mapping used during training

```python
print("Nicla Vision: Starting Real-time Inference...")
```
**Concept**: Status message indicating start of processing
**Why**: User feedback that the system is ready

```python
try:
    while True:
        data, _ = sock.recvfrom(1024)
        decoded = data.decode().strip()
        row = decoded.split(",")
```
**Concept**: Main data reception loop
**Why**: Continuously receives and processes UDP packets
**`recvfrom(1024)`**: Receives up to 1024 bytes per packet
**`decode().strip()`**: Converts bytes to string and removes whitespace
**`split(",")`**: Parses CSV-formatted data

```python
        ax = float(row[1])
        ay = float(row[2])
        az = float(row[3])
```
**Concept**: Extract accelerometer data from received packet
**Why**: Converts string data to numerical values for processing
**Indices**: Assumes specific packet format from Nicla Vision

```python
        feature = [ax, ay, az]
        prediction = score(feature)
```
**Concept**: Prepare features and run inference
**Why**: Performs same classification as Nicla Vision for verification
**Redundant processing**: Both devices run the same model

```python
        # 4. Find the result with the highest confidence
        max_val = max(prediction)
        predicted_idx = prediction.index(max_val)
        predicted_activity = activity_map[predicted_idx]
```
**Concept**: Extract prediction from probability array
**Why**: Converts model output to human-readable activity
**Same logic**: Identical to processing in main.py

```python
        # print(row, '\n')
        # print(f"Activity: {predicted_activity}")
        row.append(predicted_activity)
        # writer.writerow(row)
        print(row)
```
**Concept**: Output processing and display
**Why**: Shows received data with added prediction
**Logging**: CSV writing is commented out (was for data collection)

```python
except KeyboardInterrupt:
    print("\nStopped. File saved.")
```
**Concept**: Graceful shutdown on Ctrl+C
**Why**: Allows clean exit from the monitoring loop

```python
sock.close()
```
**Concept**: Clean up network resources
**Why**: Properly closes the UDP socket when done

---

## File 5: `recieve_data.py`

### Purpose
Data collection script for gathering labeled training data from Nicla Vision. Used during the initial data collection phase to build the training dataset.

### Line-by-Line Explanation

```python
import socket
import csv
import os
from datetime import datetime
import time
```
**Concept**: Same imports as predict_binary.py
**Why**: Needs networking, file I/O, and timing capabilities

```python
# -----------------------------
# CONFIG
# -----------------------------
UDP_IP = "0.0.0.0"
UDP_PORT = 5005
DATA_DIR = "imu_data"
# -----------------------------
```
**Concept**: Identical network configuration
**Why**: Must match Nicla Vision's transmission settings
**DATA_DIR**: Directory for storing collected datasets

```python
os.makedirs(DATA_DIR, exist_ok=True)
activity = input("Enter activity label (e.g., sitting, walking, jogging, jumping, wrist curl): ")
filename = f"{activity}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
filepath = os.path.join(DATA_DIR, filename)
```
**Concept**: Data collection setup with user input
**Why**: Creates labeled datasets for each activity type
**User input**: Allows manual labeling of data collection sessions
**Filename**: Includes activity and timestamp for organization
**Directory creation**: Ensures output directory exists

```python
f = open(filepath, "w", newline="")
writer = csv.writer(f)
writer.writerow(["timestamp", "ax", "ay", "az", "gx", "gy", "gz", "activity"])
```
**Concept**: CSV file setup for data logging
**Why**: Creates structured dataset for machine learning training
**Headers**: Define data format for later processing
**CSV format**: Standard format for ML data pipelines

```python
duration_seconds = 120
print('recording will start in 5 seconds')
for i in range(5):
    print(i)
    time.sleep(1)
start_time = time.time() 
```
**Concept**: Timed data collection session setup
**Why**: Collects consistent amounts of data for each activity
**120 seconds**: 2-minute collection sessions
**Countdown**: Gives user time to prepare for activity

```python
sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.bind((UDP_IP, UDP_PORT))
```
**Concept**: Network setup (same as predict_binary.py)
**Why**: Receives sensor data from Nicla Vision

```python
print(f"Listening on UDP port {UDP_PORT}")
print(f"Saving to {filepath}")
print('recording start')
```
**Concept**: Status messages for data collection
**Why**: Confirms recording is active and shows output file

```python
try:
    while (time.time() - start_time) < duration_seconds:
        data, addr = sock.recvfrom(1024)
        decoded = data.decode().strip()
        row = decoded.split(",")
        row.append(activity)
        writer.writerow(row)
        print(row)
```
**Concept**: Timed data collection loop
**Why**: Collects labeled sensor data for training
**Time limit**: Stops after specified duration
**Data processing**: Same packet parsing as predict_binary.py
**Labeling**: Adds user-specified activity label to each row
**Real-time display**: Shows data being collected

```python
except KeyboardInterrupt:
    print("\nStopped. File saved.")
    f.close()
```
**Concept**: Graceful shutdown with file cleanup
**Why**: Ensures data is saved even if interrupted
**File closing**: Flushes data to disk

```python
sock.close()
```
**Concept**: Network cleanup
**Why**: Properly closes UDP socket

---

## File 6: `requirements.txt`

### Purpose
Specifies Python package dependencies needed for the machine learning pipeline development and training.

### Line-by-Line Explanation

```
pandas>=1.3.0
```
**Concept**: Data manipulation and analysis library
**Why**: Essential for loading, cleaning, and processing sensor datasets
**Version**: Minimum 1.3.0 for compatibility with newer features
**Usage**: CSV file reading, data filtering, statistical analysis

```
numpy>=1.21.0
```
**Concept**: Numerical computing library
**Why**: Foundation for all numerical operations and array handling
**Usage**: Mathematical operations, array manipulations, statistical functions
**Dependency**: Required by most other ML libraries

```
matplotlib>=3.4.0
```
**Concept**: Plotting and visualization library
**Why**: Creates graphs and charts for data exploration and model evaluation
**Usage**: Activity distribution plots, sensor data visualization, confusion matrices

```
seaborn>=0.11.0
```
**Concept**: Statistical data visualization library
**Why**: Enhanced plotting capabilities built on matplotlib
**Usage**: Correlation heatmaps, distribution plots, statistical visualizations

```
scikit-learn>=1.0.0
```
**Concept**: Machine learning library
**Why**: Provides algorithms, preprocessing tools, and evaluation metrics
**Usage**: Random Forest classifier, StandardScaler, train_test_split, metrics

```
m2cgen>=0.10.0
```
**Concept**: Model-to-code generation library
**Why**: Converts trained ML models to standalone code for deployment
**Critical**: Enables TinyML deployment by eliminating library dependencies
**Usage**: Converts Random Forest to pure Python code

```
jupyter>=1.0.0
```
**Concept**: Interactive notebook environment
**Why**: Enables exploratory data analysis and iterative model development
**Usage**: Running the TinyML_HumanActivity_Assignment.ipynb notebook

---

## File 7: `TinyML_HumanActivity_Assignment.ipynb`

### Purpose
Jupyter notebook containing the complete machine learning pipeline from data exploration to model deployment. This is the main development and training environment.

### Key Sections Explanation

#### Cell 1: Project Introduction
```markdown
# TinyML Human Activity Recognition Assignment
## Complete Workflow: EDA, Preprocessing, Model Development, and Deployment
```
**Concept**: Notebook title and overview
**Why**: Documents the complete ML pipeline in one place
**Scope**: End-to-end workflow from raw data to deployed model

#### Cell 2: Data Loading
```python
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score
from m2cgen import export_to_python
```
**Concept**: Import all required libraries for ML pipeline
**Why**: Centralizes all dependencies at the beginning
**Libraries**: Data processing, ML algorithms, visualization, model conversion

```python
# Load specific CSV files
jogging_df = pd.read_csv('jogging_20251228_192721.csv')
jumping_df = pd.read_csv('jumping_20251228_192117.csv')
walking_df = pd.read_csv('walking.csv')
wrist_curl_df = pd.read_csv('wrist curl.csv')
sitting_df = pd.read_csv('sitting.csv')
```
**Concept**: Load individual activity datasets
**Why**: Each activity was collected in separate sessions for clean labeling
**File naming**: Timestamps indicate when data was collected

```python
# Combine all dataframes
all_data = [jogging_df, jumping_df, walking_df, wrist_curl_df, sitting_df]
data = pd.concat(all_data, ignore_index=True)
```
**Concept**: Merge all activity datasets into single dataframe
**Why**: Creates unified dataset for training
**`ignore_index=True`**: Resets row indices for clean merged dataset

#### Cell 3: Exploratory Data Analysis
```python
print("Dataset Shape:", data.shape)
print("\nData Types:")
print(data.dtypes)
print("\nMissing Values:")
print(data.isnull().sum())
print("\nActivity Distribution:")
print(data['activity'].value_counts())
```
**Concept**: Basic dataset statistics and quality checks
**Why**: Understanding data structure is crucial before modeling
**Checks**: Size, data types, missing values, class balance

#### Cell 4: Data Visualization
```python
plt.figure(figsize=(15, 10))

# Activity distribution
plt.subplot(2, 3, 1)
data['activity'].value_counts().plot(kind='bar')
plt.title('Activity Distribution')
plt.xticks(rotation=45)
```
**Concept**: Visualize class distribution
**Why**: Identifies potential class imbalance issues
**Bar plot**: Shows count of samples per activity

```python
# Accelerometer data by activity
activities = data['activity'].unique()
sensor_cols = ['ax', 'ay', 'az']

for i, sensor in enumerate(sensor_cols):
    plt.subplot(2, 3, i+2)
    for activity in activities:
        activity_data = data[data['activity'] == activity][sensor]
        plt.hist(activity_data, alpha=0.6, label=activity, bins=20)
    plt.title(f'{sensor} Distribution by Activity')
    plt.legend()
    plt.xlabel(sensor)
```
**Concept**: Sensor data distribution analysis by activity
**Why**: Shows how different activities create distinct sensor patterns
**Histograms**: Reveal data distributions and separability between classes

```python
# Correlation heatmap
plt.subplot(2, 3, 5)
numeric_cols = ['ax', 'ay', 'az', 'gx', 'gy', 'gz']
sns.heatmap(data[numeric_cols].corr(), annot=True, cmap='coolwarm', fmt='.2f')
plt.title('Sensor Correlation Matrix')
```
**Concept**: Feature correlation analysis
**Why**: Identifies redundant features and relationships between sensors
**Heatmap**: Visual representation of correlation coefficients

#### Cell 5: Data Preprocessing
```python
# Handle missing values
print("Missing values before cleaning:")
print(data.isnull().sum())

# Remove rows with missing values
data_clean = data.dropna()
print(f"\nData shape after removing missing values: {data_clean.shape}")
```
**Concept**: Data cleaning and quality assurance
**Why**: Missing values can cause model training failures
**Strategy**: Simple deletion (could use imputation for larger datasets)

```python
# Feature selection - using only accelerometer data for TinyML efficiency
feature_cols = ['ax', 'ay', 'az']
X = data_clean[feature_cols]
y = data_clean['activity']
```
**Concept**: Feature selection for TinyML constraints
**Why**: Accelerometer-only reduces model complexity and power consumption
**Trade-off**: Simpler model vs. potentially lower accuracy

```python
# Label encoding for target variable
label_encoder = LabelEncoder()
y_encoded = label_encoder.fit_transform(y)

print("Activity mapping:")
for i, activity in enumerate(label_encoder.classes_):
    print(f"{i}: {activity}")
```
**Concept**: Convert categorical labels to numerical format
**Why**: ML algorithms require numerical targets
**Mapping**: Creates consistent index-to-activity mapping for deployment

```python
# Feature scaling
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

print(f"\nFeature statistics after scaling:")
print(f"Mean: {X_scaled.mean(axis=0)}")
print(f"Std: {X_scaled.std(axis=0)}")
```
**Concept**: Feature standardization
**Why**: Ensures all features have similar scales for better model performance
**StandardScaler**: Transforms features to have mean=0, std=1

#### Cell 6: Model Training
```python
# Train-test split with stratification
X_train, X_test, y_train, y_test = train_test_split(
    X_scaled, y_encoded, test_size=0.2, random_state=42, stratify=y_encoded
)
```
**Concept**: Split data for training and evaluation
**Why**: Prevents overfitting and provides unbiased performance estimates
**Stratification**: Maintains class balance in both train and test sets
**80-20 split**: Standard ratio for sufficient training data

```python
# Model selection - Random Forest optimized for TinyML
model = RandomForestClassifier(
    n_estimators=10,  # Limited trees for TinyML
    max_depth=5,      # Limited depth for efficiency
    random_state=42
)
```
**Concept**: Model selection with TinyML constraints
**Why**: Random Forest provides good accuracy with interpretable structure
**Parameters**: Limited complexity for microcontroller deployment
**Trade-offs**: Smaller model size vs. potential accuracy loss

```python
# Train the model
model.fit(X_train, y_train)

# Make predictions
y_pred = model.predict(X_test)

# Evaluate model
accuracy = accuracy_score(y_test, y_pred)
print(f"Model Accuracy: {accuracy:.4f}")
```
**Concept**: Model training and evaluation
**Why**: Fits model to training data and measures performance
**Accuracy**: Primary metric for multiclass classification

#### Cell 7: Model Conversion
```python
# Convert model to Python code using m2cgen
print("Converting model to Python code using m2cgen...")
python_code = export_to_python(model)

# Save converted model to file
with open('converted_model.py', 'w') as f:
    f.write(python_code)
```
**Concept**: Convert trained model to standalone code
**Why**: Enables deployment without scikit-learn dependencies
**m2cgen**: Translates model logic to pure Python decision trees
**Critical**: This step makes TinyML deployment possible

```python
# Verify converted model consistency
print("Verifying converted model consistency...")

# Execute the converted model code
exec(python_code)

# Test on sample data
test_samples = X_test[:10]
original_predictions = model.predict(test_samples)

converted_predictions = []
for sample in test_samples:
    # The converted function is named 'score'
    result = score(sample.tolist())
    predicted_class = np.argmax(result)
    converted_predictions.append(predicted_class)
```
**Concept**: Validation of model conversion
**Why**: Ensures converted model produces identical results
**Testing**: Compares original and converted model outputs
**Quality assurance**: Critical for deployment confidence

#### Cell 8: Deployment Preparation
```python
# Create activity mapping for deployment
activity_mapping = {i: activity for i, activity in enumerate(label_encoder.classes_)}

# Save deployment parameters
import json
deployment_params = {
    'feature_cols': feature_cols,
    'activity_mapping': activity_mapping,
    'scaler_mean': scaler.mean_.tolist(),
    'scaler_scale': scaler.scale_.tolist(),
    'model_accuracy': float(accuracy)
}

with open('deployment_params.json', 'w') as f:
    json.dump(deployment_params, f, indent=2)
```
**Concept**: Package all deployment metadata
**Why**: Ensures consistent preprocessing and interpretation in deployment
**JSON format**: Portable configuration format
**Parameters**: Everything needed to replicate training preprocessing

---

## Key Concepts and Technologies

### 1. TinyML (Tiny Machine Learning)
**Definition**: Machine learning on microcontrollers with severe resource constraints
**Challenges**: Limited memory, processing power, and energy
**Solutions**: Model compression, feature reduction, efficient algorithms

### 2. Human Activity Recognition (HAR)
**Purpose**: Automatically classify human activities from sensor data
**Applications**: Health monitoring, fitness tracking, smart homes
**Sensors**: Accelerometer and gyroscope provide motion signatures

### 3. Random Forest Algorithm
**Type**: Ensemble learning method using multiple decision trees
**Advantages**: Robust, handles overfitting, provides feature importance
**TinyML suitability**: Can be converted to simple if-else statements

### 4. m2cgen (Model to Code Generator)
**Purpose**: Converts trained ML models to standalone code
**Benefits**: Eliminates library dependencies, enables embedded deployment
**Output**: Pure Python/C/Java code with identical model logic

### 5. Feature Engineering
**Accelerometer selection**: Sufficient for activity recognition, reduces complexity
**Standardization**: Ensures consistent feature scales
**Dimensionality**: 3D accelerometer provides rich motion information

### 6. Real-time Inference
**Frequency**: 10Hz provides responsive activity detection
**Latency**: Local processing eliminates network delays
**Feedback**: LED indicators provide immediate visual confirmation

### 7. UDP Communication
**Protocol choice**: Low latency, suitable for real-time streaming
**Robustness**: System continues working even if network fails
**Monitoring**: Enables remote data collection and debugging

### 8. Error Handling
**Network resilience**: Continues operation without PC connection
**Sensor robustness**: Handles IMU communication errors
**Visual feedback**: LED indicators show system status

This comprehensive explanation covers every aspect of the TinyML human activity recognition system, from data collection through deployment, explaining not just what each line does but why it's necessary and how it contributes to the overall system functionality.