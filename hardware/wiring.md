# Wiring notes

<!-- TODO: fill in the exact MCP3008 <-> Pi pin map as you wire it, following an
     Adafruit or SparkFun MCP3008 + Raspberry Pi guide. Record it here so future-you
     (and a reader) can reproduce it. -->

Key reminder: power the MCP3008 from the Pi's **3.3V** pin, not 5V — the Pi's
GPIO/SPI pins are not 5V-tolerant.

MCP3008 pin -> Pi pin:
- VDD  -> 3.3V
- VREF -> 3.3V
- AGND -> GND
- DGND -> GND
- CLK  -> SCLK  (GPIO11)
- DOUT -> MISO  (GPIO9)
- DIN  -> MOSI  (GPIO10)
- CS   -> CE0   (GPIO8)

Potentiometer: outer legs to 3.3V and GND, wiper (middle) to an MCP3008 channel (CH0).
