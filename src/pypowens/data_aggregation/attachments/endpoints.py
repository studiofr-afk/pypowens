"""Transactions attachments endpoint."""

from __future__ import annotations

from pypowens.base import BaseEndpoint
from pypowens.data_aggregation.attachments.models import TransactionAttachment


class AttachmentsEndpoint(BaseEndpoint):
    """Transaction attachments endpoint."""

    async def list(
        self,
        auth_token: str,
        transaction_id: int,
    ) -> list[TransactionAttachment]:
        """List attachments for a transaction (requires attachments feature).

        Args:
            auth_token: User's access token
            transaction_id: Transaction ID

        Returns:
            List of TransactionAttachment objects

        Example:
            ```python
            attachments = await client.attachments.list(token, txn_id)
            ```
        """
        response = await self._request(
            "GET",
            f"/users/me/transactions/{transaction_id}/attachments",
            auth_token=auth_token,
        )

        attachments_data = response.get("attachments", [])
        return [TransactionAttachment.model_validate(a) for a in attachments_data]
