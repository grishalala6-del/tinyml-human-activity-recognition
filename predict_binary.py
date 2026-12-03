import socket
import csv
import os
from datetime import datetime
import time
 
# -----------------------------
# CONFIG
# -----------------------------
UDP_IP = "0.0.0.0"
UDP_PORT = 5005
DATA_DIR = "imu_data"
# -----------------------------

# os.makedirs(DATA_DIR, exist_ok=True)
# activity = input("Enter activity label (e.g., walk, sit, swing): ")
# filename = f"{activity}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
# filepath = os.path.join(DATA_DIR, filename)

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.bind((UDP_IP, UDP_PORT))
 
print(f"Listening on UDP port {UDP_PORT}")
# print(f"Saving to {filepath}")
 
# f = open(filepath, "w", newline="")
# writer = csv.writer(f)
print(["timestamp", "ax", "ay", "az", "gx", "gy", "gz", "predicted activity"])
# writer.writerow(["timestamp", "ax", "ay", "az", "gx", "gy", "gz", "activity"])
duration_seconds = 1
# print('recording will start in 5 seconds')
for i in range(5):
    time.sleep(1)
start_time = time.time() 
# print('recording start')

def score(input):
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

activity_map = {0: "jogging", 1: "jumping", 2: "sitting", 3: "walking", 4: "wrist curl"}

print("Nicla Vision: Starting Real-time Inference...")

try:
    while True:
        data, _ = sock.recvfrom(1024)
        decoded = data.decode().strip()
        row = decoded.split(",")

        ax = float(row[1])
        ay = float(row[2])
        az = float(row[3])

        feature = [ax, ay, az]
        prediction = score(feature)
    
        # 4. Find the result with the highest confidence
        max_val = max(prediction)
        predicted_idx = prediction.index(max_val)
        predicted_activity = activity_map[predicted_idx]

        # print(row, '\n')
        # print(f"Activity: {predicted_activity}")
        row.append(predicted_activity)
        # writer.writerow(row)
        print(row)
except KeyboardInterrupt:
    print("\nStopped. File saved.")
 
sock.close()