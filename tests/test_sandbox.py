import pytest

from src.agent.sandbox import ResourceLimits


class TestResourceLimits:
    def test_resource_limits_accept_positive_numeric_values(self):
        limits = ResourceLimits(cpu_time=1, memory_mb=128, disk_mb=10)

        assert limits.cpu_time == 1
        assert limits.memory_mb == 128
        assert limits.disk_mb == 10

    @pytest.mark.parametrize(
        ("field", "value"),
        [
            ("cpu_time", 0),
            ("cpu_time", -1),
            ("memory_mb", 0),
            ("memory_mb", -128),
            ("disk_mb", 0),
            ("disk_mb", -5),
        ],
    )
    def test_resource_limits_reject_non_positive_values(self, field, value):
        kwargs = {"cpu_time": 60, "memory_mb": 512, "disk_mb": 100}
        kwargs[field] = value

        with pytest.raises(ValueError, match=f"{field} must be positive"):
            ResourceLimits(**kwargs)

    @pytest.mark.parametrize(
        ("field", "value"),
        [
            ("cpu_time", "60"),
            ("memory_mb", None),
            ("disk_mb", True),
        ],
    )
    def test_resource_limits_reject_non_numeric_values(self, field, value):
        kwargs = {"cpu_time": 60, "memory_mb": 512, "disk_mb": 100}
        kwargs[field] = value

        with pytest.raises(ValueError, match=f"{field} must be numeric"):
            ResourceLimits(**kwargs)
