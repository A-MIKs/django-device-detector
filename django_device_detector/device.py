import sys
from dataclasses import dataclass, field
from typing import Any, Dict

from device_detector import DeviceDetector

if sys.version_info >= (3, 10): # Slots=True only available in 3.10+
    dataclass_kwargs = {'slots': True}
else:
    dataclass_kwargs = {}

@dataclass(**dataclass_kwargs)  # This requires Python 3.7+.
class Device:
    """
    A picklable data-holding class that stores the complete
    parsed result from a DeviceDetector instance.
    """

    user_agent_string: str = ""

    # General / Status
    is_known: bool = False
    pretty_name: str = ""

    # Bot Details
    is_bot: bool = False
    bot_name: str = ""
    bot_category: str = ""
    bot_url: str = ""
    bot_producer_name: str = ""
    bot_producer_url: str = ""

    # Operating System Details
    os_name: str = ""
    os_version: str = ""
    os_short_name: str = ""
    os_family: str = ""
    os_platform: str = ""

    # Primary Client Details
    client_name: str = ""
    client_version: str = ""
    client_type: str = ""
    client_app_id: str = ""

    # Browser-specific attributes
    client_short_name: str = ""
    client_family: str = ""
    client_engine: str = ""
    client_engine_version: str = ""
    client_is_mobile_only: bool = False

    # Secondary Client Details
    secondary_client_name: str = ""
    secondary_client_version: str = ""
    secondary_client_type: str = ""

    # Device Details
    device_type: str = ""
    device_brand: str = ""
    device_model: str = ""

    # Top-Level Calculated Flags
    is_mobile: bool = False
    is_desktop: bool = False
    is_television: bool = False
    uses_mobile_browser: bool = False

    # Intermediate Calculated Helpers
    calculated_android_feature_phone: bool = False
    calculated_android_device_type: str = ""
    calculated_windows_tablet: bool = False
    calculated_opera_tablet: bool = False

    # Raw data (mutable defaults must use default_factory)
    raw_details: Dict[str, Any] = field(default_factory=dict)

    # === Convenience Properties (Client) ===

    @property
    def preferred_client_name(self) -> str:
        return self.secondary_client_name or self.client_name

    @property
    def preferred_client_version(self) -> str:
        return self.secondary_client_version or self.client_version

    @property
    def preferred_client_type(self) -> str:
        return self.secondary_client_type or self.client_type

    # === Convenience Properties (Device Type) ===

    @property
    def is_tablet(self) -> bool:
        return self.device_type == "tablet"

    @property
    def is_smartphone(self) -> bool:
        return self.device_type == "smartphone"

    @property
    def is_feature_phone(self) -> bool:
        return self.device_type == "feature phone"

    @property
    def is_console(self) -> bool:
        return self.device_type == "console"

    @property
    def is_wearable(self) -> bool:
        return self.device_type == "wearable"

    @property
    def is_smart_display(self) -> bool:
        return self.device_type == "smart display"

    @property
    def is_portable_media_player(self) -> bool:
        return self.device_type == "portable media player"

    @property
    def is_car_browser(self) -> bool:
        return self.device_type == "car browser"

    @property
    def is_tv(self) -> bool:
        return self.device_type == "tv"

    @property
    def is_camera(self) -> bool:
        return self.device_type == "camera"

    @property
    def is_phablet(self) -> bool:
        return self.device_type == "phablet"

    @property
    def is_smart_speaker(self) -> bool:
        return self.device_type == "smart speaker"

    @property
    def is_peripheral(self) -> bool:
        return self.device_type == "peripheral"

    def pretty_print(self) -> str:
        if not self.is_known:
            return "Unknown"

        os = f"{self.os_name} {self.os_version}".strip() or "N/A"

        client_name = (
            f"{self.preferred_client_name} {self.preferred_client_version}".strip()
        )
        client_type = self.preferred_client_type.title()

        # Improvement: Check if client_type actually exists before adding parens
        if client_name and client_type:
            client_str = f"{client_name} ({client_type})"
        elif client_name:
            client_str = client_name
        else:
            client_str = "N/A"

        model = self.device_model.strip()
        device_type = self.device_type.title() if self.device_type else ""

        if model and device_type:
            device_str = f"{model} ({device_type})"
        elif model:
            device_str = model
        elif device_type:
            device_str = device_type
        else:
            device_str = "N/A"

        return f"Client: {client_str} Device: {device_str} OS: {os}"

    def __str__(self) -> str:
        if self.is_bot:
            return f"<Device (Bot: {self.bot_name})>"
        if self.is_known:
            d_str = self.device_model or self.device_type or "Unknown Device"
            return f"<Device ({self.preferred_client_name}, {self.os_name}, {d_str})>"
        return "<Device (Unknown)>"


def get_cacheable_device(
    user_agent_string: str, parser_class=DeviceDetector, **kwargs
) -> Device:
    """
    Parses a User-Agent string and returns a Device object.
    """
    if not user_agent_string:
        return Device()

    parser = parser_class(user_agent_string, **kwargs)
    parser.parse()

    all_details = parser.all_details
    bot_data = all_details.get("bot", {}) or {}
    os_data = all_details.get("os", {}) or {}
    client_data = all_details.get("client", {}) or {}
    producer_data = bot_data.get("producer", {}) or {}

    client_is_mobile_only = False
    if hasattr(parser.client, "is_mobile_only"):
        client_is_mobile_only = parser.client.is_mobile_only()

    client_engine_version = client_data.get("engine_version", "")

    # Construct Device (Dataclass init handles the rest)
    return Device(
        user_agent_string=user_agent_string,
        is_known=parser.is_known(),
        pretty_name=parser.pretty_name(),
        is_bot=parser.is_bot(),
        bot_name=bot_data.get("name", ""),
        bot_category=bot_data.get("category", ""),
        bot_url=bot_data.get("url", ""),
        bot_producer_name=producer_data.get("name", ""),
        bot_producer_url=producer_data.get("url", ""),
        os_name=parser.os_name(),
        os_version=parser.os_version(),
        os_short_name=os_data.get("short_name", ""),
        os_family=os_data.get("family", ""),
        os_platform=os_data.get("platform", ""),
        client_name=parser.client_name(),
        client_version=parser.client_version(),
        client_type=parser.client_type(),
        client_app_id=client_data.get("app_id", ""),
        client_short_name=client_data.get("short_name", ""),
        client_family=client_data.get("family", ""),
        client_engine=parser.engine(),
        client_engine_version=client_engine_version,
        client_is_mobile_only=client_is_mobile_only,
        secondary_client_name=parser.secondary_client_name(),
        secondary_client_version=parser.secondary_client_version(),
        secondary_client_type=parser.secondary_client_type(),
        device_type=parser.device_type(),
        device_brand=parser.device_brand(),
        device_model=parser.device_model(),
        is_mobile=parser.is_mobile(),
        is_desktop=parser.is_desktop(),
        is_television=parser.is_television(),
        uses_mobile_browser=parser.uses_mobile_browser(),
        calculated_android_feature_phone=parser.android_feature_phone(),
        calculated_android_device_type=parser.android_device_type(),
        calculated_windows_tablet=parser.windows_tablet(),
        calculated_opera_tablet=parser.opera_tablet(),
        raw_details=all_details,
    )
