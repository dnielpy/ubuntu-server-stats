import time
from collections.abc import Callable

import psutil

from ubuntu_server_stats.network.filters import is_reportable_interface
from ubuntu_server_stats.network.io.models import InterfaceIoCounters, NetworkIoSnapshot


class PsutilNetworkIoSource:
    def __init__(self, clock: Callable[[], float] = time.monotonic) -> None:
        self._clock = clock

    def read(self) -> NetworkIoSnapshot:
        taken_at_seconds = self._clock()
        return NetworkIoSnapshot(
            interfaces=tuple(
                InterfaceIoCounters(
                    name=name,
                    received_bytes=counters.bytes_recv,
                    sent_bytes=counters.bytes_sent,
                )
                for name, counters in psutil.net_io_counters(pernic=True).items()
                if is_reportable_interface(name)
            ),
            taken_at_seconds=taken_at_seconds,
        )
