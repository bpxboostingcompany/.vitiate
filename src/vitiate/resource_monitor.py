from __future__ import annotations

from typing import Protocol

import psutil

from .models import ResourceSnapshot, utc_now


class ResourceProvider(Protocol):
    def snapshot(self) -> ResourceSnapshot: ...


class WindowsResourceMonitor:
    """Read process-admission metrics without depending on CS2 process internals."""

    def snapshot(self) -> ResourceSnapshot:
        memory = psutil.virtual_memory()
        disk = psutil.disk_usage("/")
        cpu = psutil.cpu_percent(interval=None)
        return ResourceSnapshot(
            timestamp=utc_now(),
            total_ram_bytes=int(memory.total),
            available_ram_bytes=int(memory.available),
            cpu_percent=float(cpu),
            disk_total_bytes=int(disk.total),
            disk_free_bytes=int(disk.free),
        )


class ResourceScheduler:
    def __init__(
        self,
        provider: ResourceProvider,
        ram_reserve_fraction: float = 0.20,
        cpu_reserve_fraction: float = 0.20,
        disk_reserve_fraction: float = 0.15,
    ) -> None:
        if not 0 < ram_reserve_fraction < 1:
            raise ValueError("invalid RAM reserve fraction")
        self.provider = provider
        self.ram_reserve_fraction = ram_reserve_fraction
        self.cpu_reserve_fraction = cpu_reserve_fraction
        self.disk_reserve_fraction = disk_reserve_fraction

    def can_admit(self, estimated_ram_bytes: int, estimated_disk_bytes: int = 0) -> tuple[bool, str]:
        snapshot = self.provider.snapshot()
        usable_ram = int(snapshot.total_ram_bytes * (1 - self.ram_reserve_fraction))
        usable_disk = int(snapshot.disk_total_bytes * (1 - self.disk_reserve_fraction))
        if estimated_ram_bytes > max(0, usable_ram - (snapshot.total_ram_bytes - snapshot.available_ram_bytes)):
            return False, "insufficient available RAM after reserve"
        if estimated_disk_bytes > max(0, usable_disk - (snapshot.disk_total_bytes - snapshot.disk_free_bytes)):
            return False, "insufficient disk capacity after reserve"
        if snapshot.cpu_percent >= (1 - self.cpu_reserve_fraction) * 100:
            return False, "CPU utilization is too high"
        return True, "admission allowed"
