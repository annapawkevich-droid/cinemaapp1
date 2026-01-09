import random
import re
from datetime import datetime


class PaymentProcessor:
    def apple_pay(self, amount_uah: int) -> tuple[bool, str]:
        ok = random.choice([True, False])  
        if ok:
            return True, f"Apple Pay: успішно ✅ ({amount_uah} грн)"
        return False, "Apple Pay: відхилено ❌ (рандом)"

    def card_pay(self, amount_uah: int, number: str, expiry: str, cvv: str) -> tuple[bool, str]:
        ok, msg = self._validate_card(number, expiry, cvv)
        if not ok:
            return False, msg

        paid = random.choice([True, True, True, False])
        if paid:
            return True, f"Карта: успішно ✅ ({amount_uah} грн)"
        return False, "Карта: відхилено ❌ (рандом)"

    def _validate_card(self, number: str, expiry: str, cvv: str) -> tuple[bool, str]:
        number = re.sub(r"\s+", "", number)

        if not number.isdigit() or len(number) != 16:
            return False, "Номер карти має бути 16 цифр."

        if not re.fullmatch(r"\d{2}/\d{2}", expiry.strip()):
            return False, "Строк дії: формат MM/YY (наприклад 08/27)."

        mm = int(expiry[:2])
        yy = int(expiry[3:])

        if mm < 1 or mm > 12:
            return False, "Місяць має бути 01-12."

        now = datetime.now()
        cur_yy = now.year % 100
        cur_mm = now.month
        if yy < cur_yy or (yy == cur_yy and mm < cur_mm):
            return False, "Карта прострочена."

        if not cvv.isdigit() or len(cvv) != 3:
            return False, "CVV має бути 3 цифри."

        return True, "OK"
