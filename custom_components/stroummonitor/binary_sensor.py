"""Binary sensor platform for StroumMonitor."""

from __future__ import annotations

from typing import TYPE_CHECKING

from homeassistant.components.binary_sensor import (
    BinarySensorEntity,
)
from homeassistant.util.dt import now

from .entity import StroumMonitorEntity

if TYPE_CHECKING:
    from homeassistant.core import HomeAssistant
    from homeassistant.helpers.entity_platform import AddEntitiesCallback

    from custom_components.stroummonitor.coordinator import (
        StroumMonitorDataUpdateCoordinator,
    )

    from .data import StroumMonitorConfigEntry


async def async_setup_entry(
    hass: HomeAssistant,  # noqa: ARG001 Unused function argument: `hass`
    entry: StroumMonitorConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    """Set up the binary_sensor platform."""
    sensors = [
        StroumMonitorPeakBinarySensor(
            coordinator=entry.runtime_data.coordinator,
        )
    ]
    async_add_entities(sensors)


class StroumMonitorPeakBinarySensor(StroumMonitorEntity, BinarySensorEntity):
    """StroumMonitor Peak Binary Sensor class."""

    _attr_name = "Peak Hour"

    def __init__(self, coordinator: StroumMonitorDataUpdateCoordinator) -> None:
        super().__init__(coordinator)
        self._attr_unique_id = f"{coordinator.config_entry.entry_id}_peak_hour"

    @property
    def is_on(self) -> bool:
        """Return true if the sensor is on."""
        data = self.coordinator.data.get("entities")[0].get("rel")[0] or {}

        if not data:
            return False

        hour = now().astimezone().hour + 1
        slot = f"p{hour:02d}00"
        return data.get(slot) == 1

    @property
    def icon(self) -> str:
        """Return the icon for the sensor."""
        return "mdi:clock-alert" if self.is_on else "mdi:clock-outline"

    @property
    def device_class(self) -> str | None:
        """Return the device class for the sensor."""
        return None
