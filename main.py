# TinyML Human Activity Recognition - Multiclass Classification
# Main deployment file for Arduino Nicla Vision
# Author: TinyML HAR Assignment

import network, time, socket
from machine import Pin, SPI, LED
from lsm6dsox import LSM6DSOX

# ---------------- CONFIGURATION ----------------
SSID = "Gl"          # WiFi network name
KEY = "12345678"     # WiFi password
PC_IP = "10.214.26.251"  # PC IP for data streaming
PORT = 5005

# ---------------- WIFI INITIALIZATION ----------------
wlan = network.WLAN(network.STA_IF)
wlan.active(True)
wlan.connect(SSID, KEY)

# LED setup
red_led = LED("LED_RED")
green_led = LED("LED_GREEN") 
blue_led = LED("LED_BLUE")

# Connection timeout
timeout = 20
while not wlan.isconnected() and timeout > 0:
    print("Connecting to WiFi...")
    time.sleep(1)
    timeout -= 1

# Check connection status
if not wlan.isconnected():
    print("❌ WiFi Connection Failed")
    red_led.on()
    while True:
        pass
else:
    print("✅ WiFi Connected Successfully")
    print(f"IP Address: {wlan.ifconfig()[0]}")
    green_led.on()
    time.sleep(1)
    green_led.off()

# ---------------- SOCKET SETUP ----------------
client = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

# ---------------- CONVERTED MODEL (m2cgen) ----------------
def score(input):
    \"\"\"
    Converted Random Forest model using m2cgen
    Input: [ax, ay, az] - 3D accelerometer data
    Output: [prob_class0, prob_class1, prob_class2, prob_class3, prob_class4]
    \"\"\"
    if input[1] <= -0.6303099989891052:
        if input[1] <= -0.731995016336441:
            if input[0] <= -0.7437744736671448:
                if input[1] <= -0.8335570096969604:
                    if input[2] <= -0.28143299371004105:
                        var0 = [1.0, 0.0, 0.0, 0.0, 0.0]
                    else:
                        var0 = [0.0, 0.9375, 0.0, 0.0625, 0.0]
                else:
                    if input[2] <= 0.03851350024342537:
                        var0 = [0.0, 0.0, 0.0, 1.0, 0.0]
                    else:
                        var0 = [1.0, 0.0, 0.0, 0.0, 0.0]
            else:
                if input[0] <= 0.2790530025959015:
                    if input[1] <= -0.8147580027580261:
                        var0 = [0.0011319900384876612, 0.003395970115462984, 0.0, 0.9954720398460494, 0.0]
                    else:
                        var0 = [0.038314176245210725, 0.0038314176245210726, 0.0, 0.9578544061302682, 0.0]
                else:
                    if input[2] <= 0.19763199985027313:
                        var0 = [0.0, 0.4666666666666667, 0.0, 0.5333333333333333, 0.0]
                    else:
                        var0 = [0.0, 0.0, 0.0, 1.0, 0.0]
        else:
            if input[0] <= 0.5545044988393784:
                if input[2] <= 0.029907499440014362:
                    if input[0] <= -0.27539050579071045:
                        var0 = [0.08108108108108109, 0.0, 0.0, 0.918918918918919, 0.0]
                    else:
                        var0 = [0.3148148148148148, 0.0, 0.0, 0.6851851851851852, 0.0]
                else:
                    if input[0] <= -0.3961794972419739:
                        var0 = [0.25, 0.0, 0.0, 0.75, 0.0]
                    else:
                        var0 = [0.8064516129032258, 0.0, 0.0, 0.1935483870967742, 0.0]
            else:
                var0 = [0.0, 1.0, 0.0, 0.0, 0.0]
    else:
        if input[2] <= -0.25982700288295746:
            if input[0] <= -0.8128049969673157:
                if input[0] <= -0.9841310083866119:
                    if input[1] <= 0.4674070030450821:
                        var0 = [0.2057877813504823, 0.6141479099678456, 0.03215434083601286, 0.0, 0.14790996784565916]
                    else:
                        var0 = [0.020560747663551402, 0.9757009345794393, 0.0, 0.0, 0.003738317757009346]
                else:
                    if input[1] <= 0.09051499888300896:
                        var0 = [0.2, 0.675, 0.0, 0.0, 0.125]
                    else:
                        var0 = [0.0008620689655172414, 0.010344827586206896, 0.9806034482758621, 0.0, 0.008189655172413794]
            else:
                if input[2] <= -0.5084840059280396:
                    if input[0] <= 0.3850705027580261:
                        var0 = [0.08484848484848485, 0.00202020202020202, 0.0, 0.0, 0.9131313131313131]
                    else:
                        var0 = [0.0, 0.0, 0.0, 0.0, 1.0]
                else:
                    if input[0] <= -0.23468049615621567:
                        var0 = [0.2054263565891473, 0.3449612403100775, 0.04263565891472868, 0.0, 0.4069767441860465]
                    else:
                        var0 = [0.03529411764705882, 0.07058823529411765, 0.0, 0.0, 0.8941176470588236]
        else:
            if input[2] <= 0.5596309900283813:
                if input[0] <= -0.0601195003837347:
                    if input[2] <= 0.13726799935102463:
                        var0 = [0.5419280290524926, 0.38345988775173323, 0.035490260812149226, 0.0008253549026081215, 0.03829646748101684]
                    else:
                        var0 = [0.6616676664667067, 0.10737852429514098, 0.0029994001199760054, 0.0, 0.22795440911817638]
                else:
                    if input[1] <= 0.2825924903154373:
                        var0 = [0.04778156996587031, 0.8832764505119454, 0.0, 0.0006825938566552901, 0.06825938566552901]
                    else:
                        var0 = [0.21875, 0.2125, 0.0, 0.0, 0.56875]
            else:
                if input[1] <= 0.7312619984149933:
                    if input[0] <= -1.6664429903030396:
                        var0 = [0.043243243243243246, 0.03783783783783784, 0.0, 0.0, 0.918918918918919]
                    else:
                        var0 = [0.0010683760683760685, 0.00035612535612535614, 0.0, 0.0, 0.9985754985754985]
                else:
                    if input[2] <= 0.7546384930610657:
                        var0 = [0.9459459459459459, 0.05405405405405406, 0.0, 0.0, 0.0]
                    else:
                        var0 = [0.0, 0.5454545454545454, 0.0, 0.0, 0.45454545454545453]
    return var0

# ---------------- ACTIVITY MAPPING ----------------
activities = ["jogging", "jumping", "sitting", "walking", "wrist_curl"]

# ---------------- LED ACTIVITY INDICATORS ----------------
def show_activity_led(activity_idx):
    \"\"\"Display activity using LED colors\"\"\"
    # Turn off all LEDs
    red_led.off()
    green_led.off()
    blue_led.off()
    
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

# ---------------- IMU SENSOR SETUP ----------------
spi = SPI(5)
cs = Pin("PF6", Pin.OUT_PP, Pin.PULL_UP)
lsm = LSM6DSOX(spi, cs)

print("🚀 TinyML Human Activity Recognition Started!")
print("Activities: 🔴Jogging 🟢Jumping 🔵Sitting 🟡Walking 🟣WristCurl")
print("Running multiclass inference at 10Hz...")

# ---------------- MAIN INFERENCE LOOP ----------------
while True:
    try:
        # Read accelerometer data
        accel = lsm.accel()
        ax, ay, az = accel[0], accel[1], accel[2]
        
        # Prepare input features (no scaling needed - model handles raw data)
        features = [ax, ay, az]
        
        # Run TinyML inference
        prediction_probs = score(features)
        
        # Get predicted class
        max_prob = max(prediction_probs)
        predicted_idx = prediction_probs.index(max_prob)
        predicted_activity = activities[predicted_idx]
        
        # Display result on LEDs
        show_activity_led(predicted_idx)
        
        # Stream data to PC (optional monitoring)
        timestamp = time.ticks_ms()
        data_packet = f"{timestamp},{ax:.4f},{ay:.4f},{az:.4f},{predicted_activity},{max_prob:.3f}"
        
        try:
            client.sendto(data_packet.encode(), (PC_IP, PORT))
        except:
            pass  # Continue inference even if PC unavailable
        
        # Console output
        print(f"Activity: {predicted_activity} (confidence: {max_prob:.3f})")
        
        # Inference frequency: 10Hz
        time.sleep_ms(100)
        
    except Exception as e:
        print(f"Error in inference loop: {e}")
        # Error indication
        red_led.on()
        time.sleep(0.5)
        red_led.off()
        time.sleep(0.5)