"""StroumMonitorEntity class."""

from __future__ import annotations

from homeassistant.helpers.device_registry import DeviceInfo
from homeassistant.helpers.update_coordinator import CoordinatorEntity

from .const import ATTRIBUTION, DOMAIN
from .coordinator import StroumMonitorDataUpdateCoordinator


class StroumMonitorEntity(CoordinatorEntity[StroumMonitorDataUpdateCoordinator]):
    """StroumMonitorEntity class."""

    _attr_attribution = ATTRIBUTION

    def __init__(self, coordinator: StroumMonitorDataUpdateCoordinator) -> None:
        """Initialize."""
        super().__init__(coordinator)
        self._attr_unique_id = coordinator.config_entry.entry_id
        self._attr_device_info = DeviceInfo(
            name="StroumMonitor",
            identifiers={
                (
                    DOMAIN,
                    coordinator.config_entry.entry_id,
                ),
            },
        )
