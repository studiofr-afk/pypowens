"""Loan amortizations endpoint for wealth aggregation."""

from __future__ import annotations

from pypowens.base import BaseEndpoint
from pypowens.wealth_aggregation.loan_amortizations.models import LoanAmortization


class LoanAmortizationsEndpoint(BaseEndpoint):
    """Loan amortizations endpoint."""

    async def list(
        self,
        auth_token: str,
        *,
        account_id: int | None = None,
    ) -> list[LoanAmortization]:
        """List loan amortizations.

        Args:
            auth_token: User's access token
            account_id: Optional loan account ID filter

        Returns:
            List of LoanAmortization objects

        Example:
            ```python
            amortizations = await client.loan_amortizations.list(token)
            # By account
            amortizations = await client.loan_amortizations.list(
                token, account_id=123
            )
            ```
        """
        if account_id:
            path = f"/users/me/accounts/{account_id}/amortizations"
        else:
            path = "/users/me/amortizations"

        response = await self._request(
            "GET",
            path,
            auth_token=auth_token,
        )

        data = response.get("amortizations", [])
        return [LoanAmortization.model_validate(la) for la in data]
