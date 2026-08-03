"""ADC layer: read analog values from the MCP3008 over SPI.

This module is the boundary between the physical world and the rest of the
program. Nothing above it should know that an MCP3008 or SPI exists — it just
asks for "the value on channel N" and gets a number back. Keeping that boundary
clean is what lets the hardware be swapped or mocked later (see tests/).
"""

from __future__ import annotations


class ADCReader:
    """Reads analog channels from an MCP3008 over SPI.

    The MCP3008 is a 10-bit ADC, so raw readings range 0..1023.
    """

    MIN_RAW = 0
    MAX_RAW = 1023

    def __init__(self, spi_bus: int = 0, spi_device: int = 0) -> None:
        """Open the SPI connection to the ADC.

        Args:
            spi_bus: SPI bus number (usually 0 on the Pi).
            spi_device: chip-select line (0 or 1).
        """
        # TODO: open spidev here, e.g.
        #   import spidev
        #   self._spi = spidev.SpiDev()
        #   self._spi.open(spi_bus, spi_device)
        #   self._spi.max_speed_hz = 1_350_000
        raise NotImplementedError("Wire up spidev in __init__")

    def read_channel(self, channel: int) -> int:
        """Return the raw 0..1023 reading for a single MCP3008 channel.

        Args:
            channel: 0..7, which ADC input to read.

        Returns:
            Raw integer reading, MIN_RAW..MAX_RAW.
        """
        if not 0 <= channel <= 7:
            raise ValueError(f"channel must be 0..7, got {channel}")
        # TODO: the classic 3-byte MCP3008 SPI transaction:
        #   r = self._spi.xfer2([1, (8 + channel) << 4, 0])
        #   return ((r[1] & 3) << 8) | r[2]
        raise NotImplementedError("Implement the MCP3008 read transaction")

    def close(self) -> None:
        """Release the SPI connection."""
        # TODO: self._spi.close()
        raise NotImplementedError
