from collections.abc import Mapping

import psutil

from ubuntu_server_stats.cpu.usage.models import CpuTimes, CpuTimesSnapshot

IDLE_FIELDS = ("idle", "iowait")
GUEST_FIELDS = ("guest", "guest_nice")


class PsutilCpuTimesSource:
    def read(self) -> CpuTimesSnapshot:
        return CpuTimesSnapshot(
            per_core=tuple(_to_cpu_times(core._asdict()) for core in psutil.cpu_times(percpu=True))
        )


def _to_cpu_times(fields: Mapping[str, float]) -> CpuTimes:
    guest_time = sum(fields.get(name, 0.0) for name in GUEST_FIELDS)
    return CpuTimes(
        idle=sum(fields.get(name, 0.0) for name in IDLE_FIELDS),
        total=sum(fields.values()) - guest_time,
    )
