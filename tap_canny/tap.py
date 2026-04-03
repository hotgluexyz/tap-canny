"""Canny tap class."""

from typing import List

from hotglue_singer_sdk import Stream, Tap
from hotglue_singer_sdk import typing as th

from tap_canny.auth import CannyAuthenticator


class TapCanny(Tap):
    """Canny tap class."""

    name = "tap-canny"

    config_jsonschema = th.PropertiesList(
        th.Property(
            "api_key",
            th.StringType,
            required=True,
            description="Canny API key. Found in Your Canny Subdomain > Settings > API.",
        ),
        th.Property(
            "access_token",
            th.StringType,
            required=False,
            description="Populated automatically from api_key via access_token_support.",
        ),
    ).to_dict()

    @classmethod
    def access_token_support(cls, connector=None):
        """Return authenticator class and dummy endpoint for API key aliasing."""
        return (CannyAuthenticator, None)

    def discover_streams(self) -> List[Stream]:
        """Return an empty list — no streams are implemented."""
        return []


if __name__ == "__main__":
    TapCanny.cli()
