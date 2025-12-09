from dataclasses import dataclass

from pymc.protocol.dtypes import VarInt, VarLong


@dataclass
class Packet:
    """
    :param VarInt lenght:
    :param VarInt packet_id:
    :param list[bytes] data:
    """

    lenght: VarInt
    packet_id: VarInt
    data: list[bytes]
