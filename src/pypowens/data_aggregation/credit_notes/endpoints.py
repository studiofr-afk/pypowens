"""Credit notes endpoint for data aggregation."""

from __future__ import annotations

from typing import Any

from pypowens.base import BaseEndpoint
from pypowens.data_aggregation.credit_notes.models import CreditNote


class CreditNotesEndpoint(BaseEndpoint):
    """Credit notes endpoint for retrieving user credit notes."""

    async def list(
        self,
        auth_token: str,
        *,
        connection_id: int | None = None,
        invoice_id: int | None = None,
        limit: int | None = None,
        offset: int | None = None,
    ) -> list[CreditNote]:
        """List credit notes for a user.

        Args:
            auth_token: User's access token
            connection_id: Optional connection ID to filter by
            invoice_id: Optional invoice ID to filter by
            limit: Maximum number of credit notes to return
            offset: Offset for pagination

        Returns:
            List of CreditNote objects

        Example:
            ```python
            credit_notes = await client.credit_notes.list(token)

            # By connection
            credit_notes = await client.credit_notes.list(
                token, connection_id=456
            )

            # By invoice
            credit_notes = await client.credit_notes.list(
                token, invoice_id=789
            )
            ```
        """
        if connection_id:
            path = f"/users/me/connections/{connection_id}/credit_notes"
        elif invoice_id:
            path = f"/users/me/invoices/{invoice_id}/credit_notes"
        else:
            path = "/users/me/credit_notes"

        params: dict[str, Any] = {}
        if limit is not None:
            params["limit"] = limit
        if offset is not None:
            params["offset"] = offset

        response = await self._request(
            "GET",
            path,
            params=params,
            auth_token=auth_token,
        )

        credit_notes_data = response.get("credit_notes", [])
        return [CreditNote.model_validate(cn) for cn in credit_notes_data]

    async def get(
        self,
        auth_token: str,
        credit_note_id: int,
    ) -> CreditNote:
        """Get a single credit note by ID.

        Args:
            auth_token: User's access token
            credit_note_id: Credit note ID

        Returns:
            CreditNote object

        Example:
            ```python
            credit_note = await client.credit_notes.get(token, 123)
            ```
        """
        response = await self._request(
            "GET",
            f"/users/me/credit_notes/{credit_note_id}",
            auth_token=auth_token,
        )

        return CreditNote.model_validate(response)
