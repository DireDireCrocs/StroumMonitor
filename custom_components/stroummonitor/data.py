"""Custom types for StroumMonitor."""

from __future__ import annotations

from dataclasses import dataclass
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from homeassistant.config_entries import ConfigEntry
    from homeassistant.loader import Integration

    from .api import StroumMonitorApiClient
    from .coordinator import StroumMonitorDataUpdateCoordinator


type StroumMonitorConfigEntry = ConfigEntry[StroumMonitorData]


@dataclass
class StroumMonitorData:
    """Data for the StroumMonitor integration."""

    client: StroumMonitorApiClient
    coordinator: StroumMonitorDataUpdateCoordinator
    integration: Integration
