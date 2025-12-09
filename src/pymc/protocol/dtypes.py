from __future__ import annotations

from dataclasses import dataclass
from typing import ClassVar, Tuple


@dataclass
class VarInt:
    value: int

    SEGMENT_BITS: ClassVar[int] = 0x7F
    CONTINUE_BIT: ClassVar[int] = 0x80
    MAX_BITS: ClassVar[int] = 32
    MAX_BYTES: ClassVar[int] = 5

    def encode(self) -> bytes:
        """
        Encode the VarInt into bytes.

        :returns bytes:
        """

        value = self.value & 0xFFFFFFFF  # ensure 32-bit
        out = bytearray()

        while True:
            if (value & ~self.SEGMENT_BITS) == 0:
                out.append(value)
                return bytes(out)

            out.append((value & self.SEGMENT_BITS) | self.CONTINUE_BIT)
            value >>= 7

    @classmethod
    def decode(cls, data: bytes | bytearray, offset: int = 0) -> Tuple[int, int]:
        """
        Decode a VarInt from data starting at offset.

        :params bytes | bytearray data:
        :params int offset:
        :returns tuple[int, int]: decoded_value, bytes_consumed
        """
        value = 0
        position = 0
        consumed = 0

        while True:
            if offset + consumed >= len(data):
                raise ValueError("Unexpected end of data while decoding VarInt")

            current = data[offset + consumed]
            consumed += 1

            value |= (current & cls.SEGMENT_BITS) << position

            if (current & cls.CONTINUE_BIT) == 0:
                break

            position += 7

            if position >= cls.MAX_BITS:
                raise ValueError("VarInt is too big")

        return value, consumed


@dataclass
class VarLong:
    value: int

    SEGMENT_BITS: ClassVar[int] = 0x7F
    CONTINUE_BIT: ClassVar[int] = 0x80
    MAX_BITS: ClassVar[int] = 64
    MAX_BYTES: ClassVar[int] = 10

    def encode(self) -> bytes:
        """
        Encode the VarLong into bytes.

        :returns bytes:
        """

        value = self.value & 0xFFFFFFFFFFFFFFFF  # ensure 64-bit
        out = bytearray()

        while True:
            if (value & ~self.SEGMENT_BITS) == 0:
                out.append(value)
                return bytes(out)

            out.append((value & self.SEGMENT_BITS) | self.CONTINUE_BIT)
            value >>= 7

    @classmethod
    def decode(cls, data: bytes | bytearray, offset: int = 0) -> Tuple[int, int]:
        """
        Decode a VarLong from data starting at offset.

        :params bytes | bytearray data:
        :params int offset:
        :returns tuple[int, int]: decoded_value, bytes_consumed
        """

        value = 0
        position = 0
        consumed = 0

        while True:
            if offset + consumed >= len(data):
                raise ValueError("Unexpected end of data while decoding VarLong")

            current = data[offset + consumed]
            consumed += 1

            value |= (current & cls.SEGMENT_BITS) << position

            if (current & cls.CONTINUE_BIT) == 0:
                break

            position += 7

            if position >= cls.MAX_BITS:
                raise ValueError("VarLong is too big")

        return value, consumed
