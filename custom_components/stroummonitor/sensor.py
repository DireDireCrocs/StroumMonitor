"""Sensor platform for StroumMonitor."""

from __future__ import annotations

from typing import TYPE_CHECKING

from homeassistant.components.sensor import SensorEntity
from homeassistant.util.dt import now

from .entity import StroumMonitorEntity
from .helpers import (
    find_next_peak,
    find_next_peak_end,
    find_next_red,
    get_day,
    get_worst_level,
)

if TYPE_CHECKING:
    from homeassistant.core import HomeAssistant
    from homeassistant.helpers.entity_platform import AddEntitiesCallback

    from .coordinator import StroumMonitorDataUpdateCoordinator
    from .data import StroumMonitorConfigEntry


async def async_setup_entry(
    hass: HomeAssistant,  # noqa: ARG001 Unused function argument: `hass`
    entry: StroumMonitorConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    """Set up the sensor platform."""
    sensors = [
        StroumMonitorStatusSensor(coordinator=entry.runtime_data.coordinator),
        StroumMonitorStatusTextSensor(coordinator=entry.runtime_data.coordinator),
        StroumMonitorTomorrowWorstSensor(coordinator=entry.runtime_data.coordinator),
        StroumMonitorNextPeakStartSensor(coordinator=entry.runtime_data.coordinator),
        StroumMonitorNextPeakEndSensor(coordinator=entry.runtime_data.coordinator),
        StroumMonitorNextRedSlotSensor(coordinator=entry.runtime_data.coordinator),
    ]

    async_add_entities(sensors)


class StroumMonitorStatusSensor(StroumMonitorEntity, SensorEntity):
    """StroumMonitor Grid Status Sensor class."""

    _attr_name = "Grid Status"

    def __init__(self, coordinator):
        super().__init__(coordinator)
        self._attr_unique_id = f"{coordinator.config_entry.entry_id}_grid_status"

    @property
    def native_value(self) -> int | None:
        root = self.coordinator.data or {}

        try:
            today = root["entities"][0]["rel"][0]
        except (KeyError, IndexError, TypeError):
            return None

        hour = now().astimezone().hour + 1
        slot = f"t{hour:02d}00"

        val = today.get(slot)
        return int(val) if val is not None else None

    @property
    def extra_state_attributes(self) -> dict:
        root = self.coordinator.data or {}

        try:
            today = root["entities"][0]["rel"][0]
        except (KeyError, IndexError, TypeError):
            today = {}

        level = self.native_value

        return {
            "status_text":
                "Green" if level == 0 else
                "Orange" if level == 1 else
                "Red" if level == 2 else
                "Unknown",

            "today_slots": {k: v for k, v in today.items() if k.startswith("t")},
            "peak_slots":  {k: v for k, v in today.items() if k.startswith("p")},
        }

    @property
    def icon(self) -> str:
        level = self.native_value
        if level == 0:
            return "mdi:check-circle"
        if level == 1:
            return "mdi:alert-circle-outline"
        if level == 2:
            return "mdi:alert-circle"
        return "mdi:help-circle"


class StroumMonitorStatusTextSensor(StroumMonitorEntity, SensorEntity):
    """StroumMonitor Grid Status Text Sensor class."""

    _attr_name = "Grid Status Text"

    def __init__(self, coordinator):
        super().__init__(coordinator)
        self._attr_unique_id = f"{coordinator.config_entry.entry_id}_status_text"

    @property
    def native_value(self) -> str:
        root = self.coordinator.data or {}

        try:
            today = root["entities"][0]["rel"][0]
        except (KeyError, IndexError, TypeError):
            return "Unknown"

        hour = now().astimezone().hour + 1
        slot = f"t{hour:02d}00"

        level = int(today.get(slot, -1))

        return (
            "Green" if level == 0 else
            "Orange" if level == 1 else
            "Red" if level == 2 else
            "Unknown"
        )

    @property
    def icon(self) -> str:
        return "mdi:information"


class StroumMonitorTomorrowWorstSensor(StroumMonitorEntity, SensorEntity):
    """StroumMonitor Worst Level Sensor class."""

    _attr_name = "Worst Level Tomorrow"

    def __init__(self,
        coordinator: StroumMonitorDataUpdateCoordinator,
    ) -> None:
        """Initialize the sensor class."""
        super().__init__(coordinator)
        self._attr_unique_id = f"{coordinator.config_entry.entry_id}_worst_tomorrow"

    @property
    def native_value(self):
        root = self.coordinator.data
        if not root:
            return None

        day = get_day(root, 1)
        return get_worst_level(day)

    @property
    def icon(self):
        v = self.native_value
        return (
            "mdi:check-circle" if v == 0 else
            "mdi:alert-circle-outline" if v == 1 else
            "mdi:alert-circle"
        )


class StroumMonitorNextPeakStartSensor(StroumMonitorEntity, SensorEntity):
    """StroumMonitor Next Peak Start Sensor class."""

    _attr_name = "Next Peak Start"

    def __init__(self,
        coordinator: StroumMonitorDataUpdateCoordinator,
    ) -> None:
        """Initialize the sensor class."""
        super().__init__(coordinator)
        self._attr_unique_id = f"{coordinator.config_entry.entry_id}_next_peak_start"

    @property
    def native_value(self):
        root = self.coordinator.data
        if not root:
            return None

        return find_next_peak(root)

    @property
    def icon(self):
        return "mdi:clock-alert"


class StroumMonitorNextPeakEndSensor(StroumMonitorEntity, SensorEntity):
    """StroumMonitor Next Peak End Sensor class."""

    _attr_name = "Next Peak End"

    def __init__(self,
        coordinator: StroumMonitorDataUpdateCoordinator,
    ) -> None:
        """Initialize the sensor class."""
        super().__init__(coordinator)
        self._attr_unique_id = f"{coordinator.config_entry.entry_id}_next_peak_end"

    @property
    def native_value(self):
        root = self.coordinator.data
        if not root:
            return None

        return find_next_peak_end(root)

    @property
    def icon(self):
        return "mdi:clock-alert"

class StroumMonitorNextRedSlotSensor(StroumMonitorEntity, SensorEntity):
    """StroumMonitor Next Red Slot Sensor class."""

    _attr_name = "Next Red Slot"

    def __init__(self,
        coordinator: StroumMonitorDataUpdateCoordinator,
    ) -> None:
        """Initialize the sensor class."""
        super().__init__(coordinator)
        self._attr_unique_id = f"{coordinator.config_entry.entry_id}_next_red_slot"

    @property
    def native_value(self):
        root = self.coordinator.data
        if not root:
            return None

        return find_next_red(root)

    @property
    def icon(self):
        return "mdi:clock-alert"
