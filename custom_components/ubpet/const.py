from __future__ import annotations

from datetime import timedelta

from homeassistant.const import Platform

DOMAIN = "ubpet"
DEFAULT_SCAN_INTERVAL = timedelta(minutes=3)

try:
    from .secrets import (
        APP_ID as DEFAULT_APP_ID,
        APP_KEY as DEFAULT_APP_KEY,
        BASE_URL as DEFAULT_BASE_URL,
        PRODUCT as DEFAULT_PRODUCT,
    )
except ImportError:
    DEFAULT_APP_ID = ""
    DEFAULT_APP_KEY = ""
    DEFAULT_BASE_URL = ""
    DEFAULT_PRODUCT = ""

CONF_APP_KEY = "app_key"
CONF_APP_ID = "app_id"
CONF_AREA_CODE = "area_code"
CONF_COUNTRY = "country"
CONF_DEVICE_ID = "device_id"
CONF_BASE_URL = "base_url"
CONF_PRODUCT = "product"

EU_BASE_URL = "https://apis-eu.airrobo-home.com"
RUSSIA_BASE_URL = "https://apis-ru.airrobo-home.com"
# Region used by the UPET-ASIA app (its privacy policy is served from apis-jp).
ASIA_BASE_URL = "https://apis-jp.airrobo-home.com"

# Countries served by the UPET-ASIA app. The Asia app may expect its own
# APP_ID/APP_KEY/PRODUCT; those can be overridden in the setup form.
ASIA_COUNTRIES = (
    "TW", "HK", "MO", "JP", "KR", "SG", "MY", "TH", "PH", "VN", "ID",
    "AU", "NZ",
)

# Countries returned by the UPET 2.1.14 region map for the European app.
SUPPORTED_COUNTRIES = (
    "AL", "AD", "AT", "BY", "BH", "BE", "BA", "BG", "HR", "CY", "CZ",
    "DK", "EE", "FO", "FI", "FR", "GE", "DE", "GI", "GR", "HU", "IS",
    "IE", "IT", "KW", "XK", "LV", "LI", "LT", "LU", "MT", "MD", "MC",
    "ME", "NL", "MK", "NO", "PT", "PL", "QA", "RO", "RU", "SE", "CH",
    "SA", "SM", "RS", "SK", "SI", "ES", "TR", "UA", "GB", "AE", "VA",
) + ASIA_COUNTRIES


def base_url_for_country(country: str) -> str:
    """Return the vendor API endpoint used by the mobile app for a country."""
    if country == "RU":
        return RUSSIA_BASE_URL
    if country in ASIA_COUNTRIES:
        return ASIA_BASE_URL
    return EU_BASE_URL


PLATFORMS = [
    Platform.SENSOR,
    Platform.BINARY_SENSOR,
    Platform.NUMBER,
    Platform.SWITCH,
    Platform.TIME,
    Platform.SELECT,
    Platform.BUTTON,
]
