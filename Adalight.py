# import serial
# import time

# # ============================================
# # CONFIG
# # ============================================

# PORT = "COM5"       # Your HC-05 COM port
# BAUD = 57600

# ADA_LEDS = 45

# FPS = 20
# FRAME_TIME = 1 / FPS

# # ============================================
# # SERIAL
# # ============================================

# ser = serial.Serial(PORT, BAUD)

# time.sleep(2)

# # ============================================
# # ADALIGHT HEADER
# # ============================================

# # Adalight:
# # "Ada" + hi + lo + checksum

# led_count_minus_1 = ADA_LEDS - 1

# hi = (led_count_minus_1 >> 8) & 0xFF
# lo = led_count_minus_1 & 0xFF

# checksum = hi ^ lo ^ 0x55

# header = bytearray([
#     ord('A'),
#     ord('d'),
#     ord('a'),
#     hi,
#     lo,
#     checksum
# ])

# print("Starting Adalight test...")
# print(f"LEDs: {ADA_LEDS}")
# print(f"FPS : {FPS}")

# # ============================================
# # MAIN LOOP
# # ============================================

# frame = 0

# while True:

#     start = time.time()

#     packet = bytearray()

#     # Add Adalight header
#     packet.extend(header)

#     # ========================================
#     # TEST PATTERN
#     #
#     # LEFT   -> RED
#     # TOP    -> GREEN
#     # RIGHT  -> BLUE
#     # BOTTOM -> WHITE
#     # ========================================

#     for zone in range(ADA_LEDS):

#         # LEFT (9)
#         if zone < 9:

#             r, g, b = 255, 0, 0

#         # TOP (19)
#         elif zone < 28:

#             r, g, b = 0, 255, 0

#         # RIGHT (9)
#         elif zone < 37:

#             r, g, b = 0, 0, 255

#         # BOTTOM (8)
#         else:

#             r, g, b = 255, 255, 255

#         # Optional animated brightness pulse
#         brightness = int(
#             128 + 127 *
#             __import__("math").sin(frame * 0.05)
#         )

#         r = (r * brightness) // 255
#         g = (g * brightness) // 255
#         b = (b * brightness) // 255

#         packet.append(r)
#         packet.append(g)
#         packet.append(b)

#     # Send full Adalight frame
#     ser.write(packet)

#     frame += 1

#     # Maintain FPS
#     elapsed = time.time() - start

#     remaining = FRAME_TIME - elapsed

#     if remaining > 0:
#         time.sleep(remaining)

import serial
import time
import math

# ============================================
# CONFIG
# ============================================

PORT = "COM5"      # Change to your HC-05 COM port
BAUD = 57600

ADA_LEDS = 48

FPS = 20
FRAME_TIME = 1 / FPS

# ============================================
# SERIAL
# ============================================

ser = serial.Serial(PORT, BAUD)

time.sleep(2)

# ============================================
# ADALIGHT HEADER
# ============================================

led_count_minus_1 = ADA_LEDS - 1

hi = (led_count_minus_1 >> 8) & 0xFF
lo = led_count_minus_1 & 0xFF

checksum = hi ^ lo ^ 0x55

header = bytearray([
    ord('A'),
    ord('d'),
    ord('a'),
    hi,
    lo,
    checksum
])

print("================================")
print(" Adalight Test Started")
print("================================")
print(f"LED Zones : {ADA_LEDS}")
print(f"FPS       : {FPS}")
print(f"COM Port  : {PORT}")
print("================================")

frame = 0

while True:

    start = time.time()

    packet = bytearray()

    packet.extend(header)

    # ========================================
    # TEST PATTERN
    #
    # LEFT   -> RED
    # TOP    -> GREEN
    # RIGHT  -> BLUE
    # BOTTOM -> WHITE
    # ========================================

    for zone in range(ADA_LEDS):

        # LEFT (10)
        if zone < 10:

            r, g, b = 255, 0, 0

        # TOP (18)
        elif zone < 28:

            r, g, b = 0, 255, 0

        # RIGHT (10)
        elif zone < 38:

            r, g, b = 0, 0, 255

        # BOTTOM (10)
        else:

            r, g, b = 255, 255, 255

        # Smooth pulse animation
        brightness = int(
            128 + 127 *
            math.sin(frame * 0.05)
        )

        r = (r * brightness) // 255
        g = (g * brightness) // 255
        b = (b * brightness) // 255

        packet.append(r)
        packet.append(g)
        packet.append(b)

    ser.write(packet)

    frame += 1

    elapsed = time.time() - start

    remaining = FRAME_TIME - elapsed

    if remaining > 0:
        time.sleep(remaining)