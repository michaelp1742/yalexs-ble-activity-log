from importlib.metadata import version

import yalexs_ble_activity_log


def test_version_matches_the_distribution() -> None:
    assert yalexs_ble_activity_log.__version__ == version("yalexs-ble-activity-log")


def test_the_package_exports_the_decoder() -> None:
    """The package exports the decoder, its record classes and enumerations."""
    assert sorted(yalexs_ble_activity_log.__all__) == [
        "AccessoryEvent",
        "AllCodesDeleted",
        "AugustLockOperationSource",
        "AugustLogType",
        "BCMTest",
        "BatteryInfo",
        "Brand",
        "BulkOperation",
        "BulkOperationType",
        "CodeAdded",
        "CodeAddedv2",
        "CodeDeleted",
        "CodeDeletedv2",
        "CodeOperation",
        "CredType",
        "CredentialAdded",
        "CredentialDeleted",
        "CredentialOperation",
        "DPSInfo",
        "DialogReboot",
        "DoorStateChanged",
        "DoorStatus",
        "FactoryReset",
        "GetLogError",
        "HomekeyOperation",
        "InvalidCredentialEntry",
        "JamState",
        "KeypadClose",
        "KeypadInfo",
        "KeypadOpen",
        "KeypadWrongCode",
        "LocalEventNotification",
        "LockCred",
        "LockDeadboltJam",
        "LockOperatingMode",
        "LockOperation",
        "LockOperationBlame",
        "LockOperationCredType",
        "LockOperationStatus",
        "LockOperationType",
        "LockStatus",
        "LogRecord",
        "LogType",
        "MatterEvent",
        "MatterEventType",
        "MatterMessage",
        "MatterRegistrationStatus",
        "OpCode",
        "OperatingMode",
        "OutOfScheduleCredential",
        "OutOfScheduleType",
        "ProductMessage",
        "Tamper",
        "TamperType",
        "WifiInfo",
        "parse_log_event_packet",
    ]
