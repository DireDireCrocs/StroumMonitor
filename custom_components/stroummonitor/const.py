"""Constants for StroumMonitor."""

from logging import Logger, getLogger

LOGGER: Logger = getLogger(__package__)

DOMAIN = "stroummonitor"
ATTRIBUTION = "Data provided by StroumMonitor (Creos Luxembourg)"
STROUMMONITOR_URL = "https://www.creos-net.lu/json/StroumMonitor.json"
