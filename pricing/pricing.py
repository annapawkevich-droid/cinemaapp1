class StandardPricing:
    def total(self, price_uah: int, tickets: int) -> int:
        return price_uah * tickets


class StudentPricing:
    def total(self, price_uah: int, tickets: int) -> int:
        return int(round(price_uah * tickets * 0.8))
