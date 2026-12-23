
from abc import ABC, abstractmethod


# Interface khusus untuk membuat laporan
class IReportGenerator(ABC):

    @abstractmethod
    def generate_report(self, data: dict) -> str:
        pass


# Interface khusus untuk mengekspor data
class IDataExporter(ABC):

    @abstractmethod
    def export_data(self, data: dict) -> str:
        pass


# Kelas yang hanya bertugas membuat laporan
class TransactionReport(IReportGenerator):

    def generate_report(self, data: dict) -> str:
        return (
            f"Laporan Transaksi\n"
            f"Total Transaksi: {data.get('total_transactions', 0)}\n"
            f"Total Pendapatan: Rp{data.get('total_revenue', 0)}"
        )


# Kelas yang hanya bertugas mengekspor data
class TransactionExporter(IDataExporter):

    def export_data(self, data: dict) -> str:
        return (
            f"ID,Total\n"
            f"{data.get('transaction_id', 0)},"
            f"{data.get('total_revenue', 0)}"
        )
