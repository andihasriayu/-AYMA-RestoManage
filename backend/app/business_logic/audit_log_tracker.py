
from collections import namedtuple, Counter, defaultdict
from abc import ABC, abstractmethod


# 1. Struktur data immutable menggunakan namedtuple
LogEntry = namedtuple(
    "LogEntry",
    ["ip_address", "endpoint", "status_code"]
)


# 2. Interface ILogTracker
class ILogTracker(ABC):

    @abstractmethod
    def record_log(self, entry: LogEntry):
        pass

    @abstractmethod
    def get_frequency_by_status(self):
        pass


# 3. Implementasi MemoryLogTracker
class MemoryLogTracker(ILogTracker):

    def __init__(self):
        # Menyimpan seluruh riwayat aktivitas
        self.history = []

        # Menghitung frekuensi setiap status code
        self.status_counter = Counter()

        # Mengelompokkan endpoint berdasarkan status code
        self.endpoints_by_status = defaultdict(list)

        # Menyimpan alamat IP unik
        self.unique_ips = set()

    def record_log(self, entry: LogEntry):
        self.history.append(entry)

        self.status_counter[entry.status_code] += 1

        self.endpoints_by_status[entry.status_code].append(
            entry.endpoint
        )

        self.unique_ips.add(entry.ip_address)

    def get_frequency_by_status(self):
        return self.status_counter.copy()

    def get_summary(self):
        return {
            "total_request": len(self.history),
            "frequency_by_status": dict(self.status_counter),
            "endpoints_by_status": {
                status: list(endpoints)
                for status, endpoints in self.endpoints_by_status.items()
            },
            "unique_ip_count": len(self.unique_ips),
            "unique_ips": sorted(self.unique_ips),
            "history": [
                {
                    "ip_address": entry.ip_address,
                    "endpoint": entry.endpoint,
                    "status_code": entry.status_code
                }
                for entry in self.history
            ]
        }


# 4. Instance tracker untuk digunakan aplikasi
memory_log_tracker = MemoryLogTracker()
