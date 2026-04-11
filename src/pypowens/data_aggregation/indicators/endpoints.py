"""Indicators endpoint for data aggregation."""

from __future__ import annotations

from pypowens.base import BaseEndpoint
from pypowens.data_aggregation.indicators.models import UserIndicators


class IndicatorsEndpoint(BaseEndpoint):
    """Indicators endpoint for retrieving computed banking metrics."""

    async def get(
        self,
        auth_token: str,
    ) -> UserIndicators:
        """Get indicators metrics computed on end user's banking data.

        Args:
            auth_token: User's access token

        Returns:
            UserIndicators object

        Example:
            ```python
            indicators = await client.indicators.get(token)
            ```
        """
        response = await self._request(
            "GET",
            "/users/me/indicators",
            auth_token=auth_token,
        )

        return UserIndicators.model_validate(response)
