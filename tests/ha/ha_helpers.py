"""Test helpers from whichever Home Assistant test package is installed.

Home Assistant 2026.11 publishes its own, pytest-homeassistant; the tests on
the oldest supported release (2026.2) still use the community package
pytest-homeassistant-custom-component, which stopped at Home Assistant 2026.10.
"""

try:
    from pytest_homeassistant.common import (
        MockConfigEntry,
        async_fire_time_changed,
        mock_restore_cache,
    )
except ImportError:  # Home Assistant before 2026.11
    from pytest_homeassistant_custom_component.common import (  # type: ignore[no-redef]
        MockConfigEntry,
        async_fire_time_changed,
        mock_restore_cache,
    )

__all__ = ["MockConfigEntry", "async_fire_time_changed", "mock_restore_cache"]
