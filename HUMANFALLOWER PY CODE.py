import cv2
import numpy as np
import urllib.request
import socket

# Try adding :81/stream (standard) or just /stream
url = "http://172.28.221.212" 

print(f"Attempting to connect to {url}...")

try:
    # We add a 5-second timeout so it doesn't hang forever
    stream = urllib.request.urlopen(url, timeout=5)
    print("Connection Successful! Starting Video...")
    bytes_data = b''
    
    while True:
        bytes_data += stream.read(1024)
        a = bytes_data.find(b'\xff\xd8')
        b = bytes_data.find(b'\xff\xd9')
        
        if a != -1 and b != -1:
            jpg = bytes_data[a:b+2]
            bytes_data = bytes_data[b+2:]
            img = cv2.imdecode(np.frombuffer(jpg, dtype=np.uint8), cv2.IMREAD_COLOR)
            
            if img is not None:
                cv2.imshow('ESP32-CAM Live Feed', img)
            
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

except socket.timeout:
    print("Error: Connection Timed Out. Your Wi-Fi is likely blocking the device.")
except Exception as e:
    print(f"Error: {e}")

cv2.destroyAllWindows()
