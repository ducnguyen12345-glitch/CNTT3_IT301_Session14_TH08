
"""Sổ tồn kho theo mã SKU của Coolmate."""
import timeit


class StockV1:
    """Giải pháp 1: sử dụng List."""

    def __init__(self):
        self._rows = []

    def add(self, sku, qty):
        """Nhập hàng, trả về số lượng tồn mới."""
        sku = sku.upper()

        for row in self._rows:
            if row[0] == sku:
                row[1] += qty
                return row[1]

        self._rows.append([sku, qty])
        return qty

    def take(self, sku, qty):
        """Xuất hàng, trả về số lượng còn lại."""
        sku = sku.upper()

        for row in self._rows:
            if row[0] == sku:
                if row[1] < qty:
                    raise ValueError(
                        f"Không đủ hàng {sku} (còn {row[1]})"
                    )

                row[1] -= qty
                return row[1]

        raise ValueError(f"Không có mã {sku}")

    def qty(self, sku):
        """Tra số lượng tồn."""
        sku = sku.upper()

        for row in self._rows:
            if row[0] == sku:
                return row[1]

        raise ValueError(f"Không có mã {sku}")

    def size(self):
        return len(self._rows)

    def pairs(self):
        return [(row[0], row[1]) for row in self._rows]


class StockV2:
    """Giải pháp 2: Hash Table sử dụng Chaining."""

    def __init__(self):
        self._capacity = 8
        self._buckets = [[] for _ in range(self._capacity)]
        self._size = 0

    def _hash(self, sku):
        """Tính vị trí bucket từ SKU."""
        total = 0

        for char in sku:
            total = total * 31 + ord(char)

        return total % self._capacity

    def _resize(self):
        """Gấp đôi bảng và phân bố lại dữ liệu."""
        old_buckets = self._buckets

        self._capacity *= 2
        self._buckets = [[] for _ in range(self._capacity)]

        for bucket in old_buckets:
            for sku, quantity in bucket:
                index = self._hash(sku)
                self._buckets[index].append([sku, quantity])

    def add(self, sku, qty):
        """Nhập hàng, trả về số lượng tồn mới."""
        sku = sku.upper()
        index = self._hash(sku)

        for row in self._buckets[index]:
            if row[0] == sku:
                row[1] += qty
                return row[1]

        self._buckets[index].append([sku, qty])
        self._size += 1

        if self._size / self._capacity > 0.75:
            self._resize()

        return qty

    def take(self, sku, qty):
        """Xuất hàng, trả về số lượng còn lại."""
        sku = sku.upper()
        index = self._hash(sku)

        for row in self._buckets[index]:
            if row[0] == sku:
                if row[1] < qty:
                    raise ValueError(
                        f"Không đủ hàng {sku} (còn {row[1]})"
                    )

                row[1] -= qty
                return row[1]

        raise ValueError(f"Không có mã {sku}")

    def qty(self, sku):
        """Tra số lượng tồn."""
        sku = sku.upper()
        index = self._hash(sku)

        for row in self._buckets[index]:
            if row[0] == sku:
                return row[1]

        raise ValueError(f"Không có mã {sku}")

    def size(self):
        return self._size

    def pairs(self):
        result = []

        for bucket in self._buckets:
            for row in bucket:
                result.append((row[0], row[1]))

        return result


class Store:
    def __init__(self, stock):
        self.stock = stock


def make_store(cls=StockV1):
    stock = cls()

    for sku, qty in (
        ("AT-BASIC-M", 120),
        ("AT-BASIC-L", 80),
        ("QJ-SHORT-M", 45),
        ("TAT-COTTON", 300),
        ("AK-GIO-XL", 12),
        ("QL-JOG-L", 0)
    ):
        stock.add(sku, qty)

    return Store(stock)


def parse(text):
    """Đọc dòng hàng dạng SKU xSỐ."""
    original = text.strip()
    parts = original.split()

    if len(parts) != 2:
        raise ValueError(f"Dòng hàng sai dạng: {original}")

    sku = parts[0].upper()
    amount = parts[1]

    if len(sku) < 3 or len(sku) > 15:
        raise ValueError(f"Dòng hàng sai dạng: {original}")

    for char in sku:
        if not (char.isascii() and char.isalnum()) and char != "-":
            raise ValueError(f"Dòng hàng sai dạng: {original}")

    if len(amount) < 2 or amount[0].lower() != "x":
        raise ValueError(f"Dòng hàng sai dạng: {original}")

    number = amount[1:]

    if not number.isascii() or not number.isdigit():
        raise ValueError(f"Dòng hàng sai dạng: {original}")

    qty = int(number)

    if qty < 1 or qty > 10000:
        raise ValueError(f"Dòng hàng sai dạng: {original}")

    return sku, qty


def switch(store, cls):
    """Đổi giải pháp nhưng giữ nguyên dữ liệu."""
    old_stock = store.stock
    new_stock = cls()

    for sku, quantity in old_stock.pairs():
        new_stock.add(sku, quantity)

    store.stock = new_stock
    return store


def workload(cls, n):
    """Nhập n mã, sau đó n lần xuất và n lần tra."""
    s = cls()

    for i in range(n):
        s.add("SKU%06d" % i, 5)

    for i in range(n):
        s.take("SKU%06d" % ((i * 7919) % n), 1)
        s.qty("SKU%06d" % ((i * 104729) % n))


def benchmark(sizes):
    """Đo thời gian hai giải pháp, đơn vị ms."""
    results = []

    for n in sizes:
        time_v1 = timeit.timeit(lambda: workload(StockV1, n),number=1) * 1000
        time_v2 = timeit.timeit(lambda: workload(StockV2, n),number=1) * 1000

        results.append((n, time_v1, time_v2))

    return results

