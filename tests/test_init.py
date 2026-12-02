from importlib.metadata import version

import yalexs_ble_activity_log


def test_version_matches_the_distribution() -> None:
    assert yalexs_ble_activity_log.__version__ == version("yalexs-ble-activity-log")
