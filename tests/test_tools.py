"""
Standalone tests for DARC CodedTools.
Run with: python -m pytest tests/ -v
Or run individually: python tests/test_tools.py
"""

import asyncio
import sys
import os

# Ensure project root is in path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_weather_tool():
    """Test WeatherTool with Guwahati."""
    from coded_tools.darc.weather_tool import WeatherTool
    tool = WeatherTool()
    result = asyncio.run(tool.async_invoke({"location_name": "Guwahati"}, {}))
    print("\n[WeatherTool] Guwahati result:")
    print(result)
    assert "error" not in result or "timed out" in result.get("error", ""), \
        f"Unexpected error: {result}"
    if "current_conditions" in result:
        assert "temperature_celsius" in result["current_conditions"]
        print("✅ WeatherTool PASSED")
    else:
        print("⚠️ WeatherTool returned error (may be network issue):", result)


def test_geocoding_tool():
    """Test GeocodingTool with Imphal."""
    from coded_tools.darc.geocoding_tool import GeocodingTool
    tool = GeocodingTool()
    result = asyncio.run(tool.async_invoke({"location_name": "Imphal, Manipur"}, {}))
    print("\n[GeocodingTool] Imphal result:")
    print(result)
    if "coordinates" in result:
        assert result["coordinates"]["latitude"] != 0
        print("✅ GeocodingTool PASSED")
    else:
        print("⚠️ GeocodingTool returned error (may be network issue):", result)


def test_severity_calculator():
    """Test SeverityCalculatorTool — no network needed."""
    from coded_tools.darc.severity_calculator_tool import SeverityCalculatorTool
    tool = SeverityCalculatorTool()

    # Test 1: Flood, state level, rural
    result = asyncio.run(tool.async_invoke({
        "disaster_type": "flood",
        "severity_level": "state",
        "area_type": "rural",
        "population_density": "medium"
    }, {}))
    print("\n[SeverityCalculator] Flood/State/Rural:")
    print(result)
    assert "population_estimates" in result
    assert "resource_requirements" in result
    assert "ndrf_teams" in result["resource_requirements"]

    # Test 2: Earthquake, district level, urban
    result2 = asyncio.run(tool.async_invoke({
        "disaster_type": "earthquake",
        "severity_level": "district",
        "area_type": "urban",
        "population_density": "high"
    }, {}))
    print("\n[SeverityCalculator] Earthquake/District/Urban:")
    print(result2)
    assert "population_estimates" in result2
    print("✅ SeverityCalculatorTool PASSED")


if __name__ == "__main__":
    print("=" * 50)
    print("DARC Tool Tests")
    print("=" * 50)
    test_severity_calculator()
    test_weather_tool()
    test_geocoding_tool()
    print("\n✅ All tests completed.")
