"""AutoRail: local, deterministic procurement workflow prototype."""

from dataclasses import dataclass, field
from enum import Enum


class Status(str, Enum):
    REQUESTED = "requested"
    QUOTED = "quoted"
    APPROVED = "approved"
    ORDERED = "ordered"


@dataclass(frozen=True)
class Quote:
    supplier: str
    total_minor: int
    currency: str
    lead_days: int

    def __post_init__(self):
        if not self.supplier.strip() or self.total_minor <= 0 or self.lead_days < 0:
            raise ValueError("Invalid supplier, price, or lead time")
        if len(self.currency) != 3 or not self.currency.isupper() or not self.currency.isalpha():
            raise ValueError("Use a three-letter uppercase currency code")


@dataclass
class PurchaseRequest:
    item: str
    quantity: int
    budget_minor: int
    currency: str
    max_lead_days: int
    status: Status = field(default=Status.REQUESTED, init=False)
    quotes: list[Quote] = field(default_factory=list, init=False)
    selected: Quote | None = field(default=None, init=False)

    def __post_init__(self):
        if not self.item.strip() or self.quantity <= 0 or self.budget_minor <= 0 or self.max_lead_days < 0:
            raise ValueError("Invalid purchase request")
        if len(self.currency) != 3 or not self.currency.isupper() or not self.currency.isalpha():
            raise ValueError("Use a three-letter uppercase currency code")

    def add_quote(self, quote: Quote) -> None:
        if self.status not in (Status.REQUESTED, Status.QUOTED):
            raise ValueError("Quotes cannot be changed after approval")
        if quote.currency != self.currency:
            raise ValueError("Currency mismatch")
        self.quotes.append(quote)
        self.status = Status.QUOTED

    def recommend(self) -> Quote:
        eligible = [
            q for q in self.quotes
            if q.total_minor <= self.budget_minor and q.lead_days <= self.max_lead_days
        ]
        if not eligible:
            raise ValueError("No quotes satisfy the budget and delivery limit")
        return min(eligible, key=lambda q: (q.total_minor, q.lead_days, q.supplier))

    def approve(self) -> Quote:
        if self.status != Status.QUOTED:
            raise ValueError("Approval requires a quoted request")
        self.selected = self.recommend()
        self.status = Status.APPROVED
        return self.selected

    def place_order(self) -> dict:
        if self.status != Status.APPROVED or self.selected is None:
            raise ValueError("An approved quote is required")
        self.status = Status.ORDERED
        return {
            "item": self.item,
            "quantity": self.quantity,
            "supplier": self.selected.supplier,
            "total_minor": self.selected.total_minor,
            "currency": self.currency,
            "status": self.status.value,
        }


def demo() -> None:
    request = PurchaseRequest("Packaging boxes", 100, 150000, "CZK", 7)
    request.add_quote(Quote("Supplier A", 130000, "CZK", 4))
    request.add_quote(Quote("Supplier B", 120000, "CZK", 6))
    request.approve()
    print(request.place_order())


if __name__ == "__main__":
    demo()
