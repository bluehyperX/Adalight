#define FASTLED_ALLOW_INTERRUPTS 1
#define FASTLED_INTERRUPT_RETRY_COUNT 1

#include <FastLED.h>

#define LED_PIN      4
#define NUM_LEDS     133
#define ADA_LEDS     48
#define BRIGHTNESS   40

CRGB leds[NUM_LEDS];

// =====================================================
// ZONE DISTRIBUTION
//
// LEFT   = 10 zones = 20 LEDs
// TOP    = 18 zones = 46 LEDs
// RIGHT  = 10 zones = 20 LEDs
// BOTTOM = 10 zones = 47 LEDs
//
// =====================================================

const uint8_t zoneSizes[ADA_LEDS] = {

    // =================================
    // LEFT (20 LEDs / 10 zones)
    // =================================
    2,2,2,2,2,2,2,2,2,2,

    // =================================
    // TOP (46 LEDs / 18 zones)
    // =================================
    // 3,2,3,2,3,2,3,2,3,
    // 2,3,2,3,2,3,2,3,3,

    2,2,3,2,3,2,3,3,3,3,3,3,2,3,2,3,2,2,

    // =================================
    // RIGHT (20 LEDs / 10 zones)
    // =================================
    2,2,2,2,2,2,2,2,2,2,

    // =================================
    // BOTTOM (47 LEDs / 10 zones)
    // =================================
    5,5,5,4,5,4,5,4,5,5
};

uint8_t prefix[] = {'A', 'd', 'a'};

void setup() {

    FastLED.addLeds<WS2812B, LED_PIN, GRB>(
        leds,
        NUM_LEDS
    );

    FastLED.setBrightness(BRIGHTNESS);

    FastLED.setMaxPowerInVoltsAndMilliamps(
        5,
        1700
    );

    // Reduces tiny flicker
    FastLED.setDither(0);

    Serial.begin(57600);

    FastLED.clear();
    FastLED.show();

    // =================================
    // Startup test
    // =================================

    FastLED.showColor(CRGB::Red);
    delay(300);

    FastLED.showColor(CRGB::Green);
    delay(300);

    FastLED.showColor(CRGB::Blue);
    delay(300);

    FastLED.clear();
    FastLED.show();
}

void loop() {

    // =================================
    // Wait for "Ada"
    // =================================

    for (int i = 0; i < 3; i++) {

        while (!Serial.available());

        if (Serial.read() != prefix[i]) {

            i = -1;
        }
    }

    // =================================
    // Read hi, lo, checksum
    // =================================

    while (Serial.available() < 3);

    uint8_t hi  = Serial.read();
    uint8_t lo  = Serial.read();
    uint8_t chk = Serial.read();

    // Validate checksum
    if (chk != (hi ^ lo ^ 0x55)) {

        return;
    }

    int ledCount =
        ((hi << 8) | lo) + 1;

    // Safety check
    if (ledCount != ADA_LEDS) {

        return;
    }

    // =================================
    // Read RGB data
    // =================================

    int ledIndex = 0;

    for (int zone = 0;
         zone < ADA_LEDS;
         zone++) {

        while (Serial.available() < 3);

        uint8_t r = Serial.read();
        uint8_t g = Serial.read();
        uint8_t b = Serial.read();

        // Expand logical zone
        // into physical LEDs

        for (int i = 0;
             i < zoneSizes[zone];
             i++) {

            if (ledIndex < NUM_LEDS) {

                leds[ledIndex++] =
                    CRGB(r, g, b);
            }
        }
    }

    FastLED.show();
}