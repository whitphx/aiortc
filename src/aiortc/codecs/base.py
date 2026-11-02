from abc import ABCMeta, abstractmethod

from av.frame import Frame
from av.packet import Packet

from ..jitterbuffer import JitterFrame

# The maximum size of a video RTP payload, which keeps RTP packets with their
# extensions and the RTX sequence number within the 1200 bytes libwebrtc uses.
# See https://webrtc.googlesource.com/src/+/8290a27b8d720439e99762bcfa9b51afc9a9d613/media/base/media_constants.h#25
PACKET_MAX = 1150


class Decoder(metaclass=ABCMeta):
    @abstractmethod
    def decode(self, encoded_frame: JitterFrame) -> list[Frame]:
        pass  # pragma: no cover


class Encoder(metaclass=ABCMeta):
    @abstractmethod
    def encode(
        self, frame: Frame, force_keyframe: bool = False
    ) -> tuple[list[bytes], int]:
        pass  # pragma: no cover

    @abstractmethod
    def pack(self, packet: Packet) -> tuple[list[bytes], int]:
        pass  # pragma: no cover

    @abstractmethod
    def reset(self) -> None:
        """
        Discard the state built from previous frames, before encoding frames
        from a different source.
        """
        pass  # pragma: no cover
