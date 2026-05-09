from __future__ import annotations

from dataclasses import dataclass
from datetime import date


@dataclass(frozen=True)
class AccountWriteOptions:
    name: str | None = None
    type: str | None = None
    description: str | None = None
    default: bool | None = None


@dataclass(frozen=True)
class CategoryWriteOptions:
    name: str | None = None
    color: str | None = None
    parent_id: int | None = None


@dataclass(frozen=True)
class CreditCardWriteOptions:
    name: str | None = None
    due_day: int | None = None
    closing_day: int | None = None
    card_network: str | None = None
    limit_cents: int | None = None
    description: str | None = None
    default: bool | None = None


@dataclass(frozen=True)
class TransactionWriteOptions:
    description: str
    date: date
    amount_cents: int
    category_id: int
    account_id: int | None = None
    paid: bool | None = None
    notes: str | None = None
    credit_card_id: int | None = None
    credit_card_invoice_id: int | None = None
    tags: list[str] | None = None
    periodicity: str | None = None
    total: int | None = None


@dataclass(frozen=True)
class TransactionUpdateOptions:
    description: str | None = None
    date: date | None = None
    amount_cents: int | None = None
    category_id: int | None = None
    account_id: int | None = None
    paid: bool | None = None
    notes: str | None = None
    credit_card_id: int | None = None
    tags: list[str] | None = None
    update_future: bool | None = None
    update_all: bool | None = None


@dataclass(frozen=True)
class TransferWriteOptions:
    credit_account_id: int
    debit_account_id: int
    amount_cents: int
    date: date
    paid: bool | None = None
    tags: list[str] | None = None
