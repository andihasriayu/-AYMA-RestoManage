
class BusinessRuleError(Exception):
    """Exception dasar untuk kesalahan aturan bisnis."""
    pass


class ResourceNotFoundError(BusinessRuleError):
    """Data yang dicari tidak ditemukan."""
    pass


class InvalidStockError(BusinessRuleError):
    """Kesalahan yang berkaitan dengan persediaan bahan baku."""
    pass


class InvalidIngredientError(BusinessRuleError):
    """Kesalahan validasi data bahan baku."""
    pass


class InvalidCategoryError(BusinessRuleError):
    """Kesalahan validasi data kategori."""
    pass


class InvalidMenuError(BusinessRuleError):
    """Kesalahan validasi data menu."""
    pass


class InvalidOrderError(BusinessRuleError):
    """Kesalahan validasi dan aturan pesanan."""
    pass


class InvalidTransactionError(BusinessRuleError):
    """Kesalahan dalam proses transaksi pembayaran."""
    pass
