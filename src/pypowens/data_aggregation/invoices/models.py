"""Invoice models for data aggregation."""

from __future__ import annotations

from datetime import datetime

from pydantic import BaseModel, Field


class InvoiceAmount(BaseModel):
    """Monetary amount with currency for invoices."""

    value: float
    currency: str | None = None


class Taxes(BaseModel):
    """Tax information on an invoice item."""

    type: str | None = None
    amount: InvoiceAmount | None = None
    rate: float | None = None


class Discount(BaseModel):
    """Discount applied to an invoice or item."""

    type: str | None = None
    amount: InvoiceAmount | None = None
    rate: float | None = None


class CustomerAddress(BaseModel):
    """Customer address (shipping or billing)."""

    street: str | None = None
    city: str | None = None
    postal_code: str | None = Field(default=None, alias="postal_code")
    country: str | None = None
    state: str | None = None


class Customer(BaseModel):
    """Customer information on an invoice."""

    name: str | None = None
    type: str | None = None
    email: str | None = None
    phone: str | None = None
    shipping_address: CustomerAddress | None = Field(
        default=None, alias="shipping_address"
    )
    billing_address: CustomerAddress | None = Field(
        default=None, alias="billing_address"
    )


class InvoicerAddress(BaseModel):
    """Invoicer shipping address."""

    street: str | None = None
    city: str | None = None
    postal_code: str | None = Field(default=None, alias="postal_code")
    country: str | None = None
    state: str | None = None


class Invoicer(BaseModel):
    """Invoicer (seller) information."""

    name: str | None = None
    email: str | None = None
    phone: str | None = None
    shipping_address: InvoicerAddress | None = Field(
        default=None, alias="shipping_address"
    )


class InvoiceItem(BaseModel):
    """Line item on an invoice."""

    description: str | None = None
    quantity: float | None = None
    unit_price: InvoiceAmount | None = Field(default=None, alias="unit_price")
    amount: InvoiceAmount | None = None
    taxes: list[Taxes] | None = None
    discount: Discount | None = None


class Invoice(BaseModel):
    """Invoice model."""

    id: int
    id_connection: int | None = Field(default=None, alias="id_connection")
    id_account: int | None = Field(default=None, alias="id_account")
    id_user: int | None = Field(default=None, alias="id_user")

    number: str | None = None
    label: str | None = None
    status: str | None = None
    date: str | None = None
    due_date: str | None = Field(default=None, alias="due_date")

    total: InvoiceAmount | None = None
    subtotal: InvoiceAmount | None = None
    total_tax: InvoiceAmount | None = Field(default=None, alias="total_tax")

    currency: str | None = None

    items: list[InvoiceItem] | None = None
    taxes: list[Taxes] | None = None
    discount: Discount | None = None

    customer: Customer | None = None
    invoicer: Invoicer | None = None

    last_update: datetime | None = Field(default=None, alias="last_update")
    deleted: datetime | None = None
