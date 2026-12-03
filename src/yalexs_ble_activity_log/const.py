"""The activity log's record types and enumerations.

This module is derived from yalexs-ble's const module and changed.
"""

from __future__ import annotations

from enum import Enum, IntEnum, IntFlag
from typing import Self, TypeVar, cast

from yalexs_ble import LOG_TYPE_GET_LOG_ERROR

_EnumT = TypeVar("_EnumT", bound=Enum)


def _unknown_member(cls: type[_EnumT], member: _EnumT, value: int) -> _EnumT:
    """Name member UNKNOWN_xx for value; a one-byte value is kept so repeats share."""
    member._name_ = f"UNKNOWN_{value:02X}"
    member._value_ = value
    if value > 0xFF:
        # Not registered: a two-byte field could register 65536 of them from bad frames.
        return member
    return cast(_EnumT, cls._value2member_map_.setdefault(value, member))


class _OpenIntEnum(IntEnum):
    """An IntEnum that keeps a value it does not name as an UNKNOWN_xx member."""

    @classmethod
    def _missing_(cls, value: object) -> Self | None:
        if not isinstance(value, int):
            return None
        return _unknown_member(cls, int.__new__(cls, value), value)


class _OpenEnum(Enum):
    """An Enum that keeps a value it does not name as an UNKNOWN_xx member."""

    @classmethod
    def _missing_(cls, value: object) -> Self | None:
        if not isinstance(value, int):
            return None
        return _unknown_member(cls, object.__new__(cls), value)


class OpCode(_OpenEnum):
    """The opCode at byte 5 of a type 0x00 record; an unnamed value is UNKNOWN_xx."""

    # Based on the vendor's term. Locks have been observed to record a lock or unlock
    # commanded over BLE with this value.
    DOOR_STATE_CHANGED = 0x00
    DOOR_MANUAL_STATE_CHANGE = 0x01
    KNOCK_RECEIVED = 0x02
    BLUETOOTH_RECEIVED = 0x03
    ANOMALY = 0x04
    AUTO_RELOCK = 0x05
    AUTO_RETRY = 0x06
    OVER_TEMP = 0x07
    BURN_IN = 0x08
    HOME_KIT = 0x09
    Z_WAVE = 0x0A
    ONE_TOUCH = 0x0B
    INSIDE_BUTTON = 0x0C
    DOOR_SENSE = 0x0E
    LOW_BAT_AUTO_UNLOCK = 0x0F
    ESCAPE_UNLOCK = 0x10
    UWB = 0x11
    EXTERNAL_MODULE_OPERATION = 0x12
    SHABBAT_MODE = 0x13
    SCHEDULED_OPERATION = 0x14
    MATTER = 0x15
    DOUBLE_PRESS = 0x17
    ALIRO = 0x18
    UNDEFINED = 0xFF


class LockStatus(_OpenEnum):
    """A record's lock state; an unnamed value is UNKNOWN_xx."""

    UNKNOWN = 0x00
    UNKNOWN_01 = 0x01  # Calibrating
    UNLOCKING = 0x02
    UNLOCKED = 0x03
    LOCKING = 0x04
    LOCKED = 0x05
    UNKNOWN_06 = 0x06  # PolDiscovery
    JAMMED = 0x07  # STATICPOSITION
    UNLATCHING = 0x09
    UNLATCHED = 0x0A
    INTEGRATED_OTHER_SYSTEM = 0x0B
    SECUREMODE = 0x0C
    MASTER_CODE_NOT_SET = 0x0D
    DEFAULT_MASTER_CODE_SET = 0x0E
    LOCK_NOT_HANDED = 0x0F
    SHABBAT_MODE = 0x10
    INTERNAL_FORCED_LOCKED = 0x11


class DoorStatus(_OpenEnum):
    """A record's door state; an unnamed value is UNKNOWN_xx."""

    UNKNOWN = 0x00  # Init
    CLOSED = 0x01
    AJAR = 0x02
    OPENED = 0x03
    UNKNOWN_04 = 0x04  # Unknown


class Brand(Enum):
    """The brand a lock is paired with, which sets its activity log's numbering."""

    YALE = "yale"
    AUGUST = "august"


class LogType(IntEnum):
    """The log_type at byte 4 of a GetLog reply, in Yale's numbering."""

    LOCK_OPERATION = 0x00
    KEYPAD_OPEN = 0x01
    KEYPAD_WRONG_CODE = 0x02
    CODE_ADDED = 0x03
    KEYPAD_INFO = 0x04
    CODE_DELETED = 0x05
    ALL_CODES_DELETED = 0x06
    CODE_OPERATION = 0x07
    KEYPAD_CLOSE = 0x08
    FACTORY_RESET = 0x09
    CODE_ADDED_V2 = 0x0A
    CODE_DELETED_V2 = 0x0B
    CREDENTIAL_ADDED = 0x0C
    CREDENTIAL_DELETED = 0x0D
    CREDENTIAL_OPERATION = 0x0E
    TAMPER = 0x0F
    BCM_TEST = 0x10
    ACCESSORY_EVENT = 0x11
    HOMEKEY_OPERATION = 0x12
    DPS_INFO = 0x13
    BATTERY_INFO = 0x15
    LOCAL_EVENT_NOTIFICATION = 0x16
    PRODUCT_MESSAGE = 0x17
    MATTER_MESSAGE = 0x18
    DOOR_STATE_CHANGED = 0x20
    DIALOG_REBOOT = 0x40
    GET_LOG_ERROR = LOG_TYPE_GET_LOG_ERROR


class AugustLogType(IntEnum):
    """The log_type at byte 4 of a GetLog reply, in August's numbering."""

    LOCK_OPERATION = 0x00
    KEYPAD_OPEN = 0x01
    KEYPAD_WRONG_CODE = 0x02
    CODE_ADDED = 0x03
    KEYPAD_INFO = 0x04
    CODE_DELETED = 0x05
    ALL_CODES_DELETED = 0x06
    CODE_OPERATION = 0x07
    KEYPAD_CLOSE = 0x08
    FACTORY_RESET = 0x09
    CODE_ADDED_V2 = 0x0A
    CODE_DELETED_V2 = 0x0B
    EXTERNAL_CREDENTIAL_ADDED = 0x0C
    EXTERNAL_CREDENTIAL_DELETED = 0x0D
    CREDENTIAL_OPERATION = 0x0E
    TAMPER = 0x0F
    BCM_TEST = 0x10
    ACCESSORY_EVENT = 0x11
    HOMEKEY_OPERATION = 0x12
    DPS_INFO = 0x13
    LOCK_OPERATING_MODE = 0x14
    WIFI_INFO = 0x15
    LOCK_DEADBOLT_JAM = 0x16
    INVALID_CREDENTIAL_ENTRY = 0x17
    MATTER_EVENT = 0x18
    LOCK_OPERATION_BLAME = 0x19
    OUT_OF_SCHEDULE_CREDENTIAL = 0x1D
    BULK_OPERATION = 0x1E
    DOOR_STATE_CHANGED = 0x20
    DIALOG_REBOOT = 0x40
    GET_LOG_ERROR = LOG_TYPE_GET_LOG_ERROR


class LockCred(_OpenIntEnum):
    """The credential type of a credential record."""

    PIN = 0x00
    RF = 0x01
    FINGER = 0x02
    FACE = 0x04
    INSIDE_DOOR_PIN = 0x05
    PALM = 0x06
    ALIRO = 0x08
    ALL = 0xFF


class TamperType(_OpenIntEnum):
    """The tamper type of a Tamper record."""

    CLEAR = 0x00
    TOO_MANY_AUTH_ERRORS = 0x01
    FRONT_REMOVED = 0x02
    DOOR_FORCED_OPEN = 0x03
    HIGH_TEMPERATURE = 0x04
    TOO_MANY_AUTH_ERRORS_PIN = 0x05
    TOO_MANY_AUTH_ERRORS_PIN_CLEARED = 0x06
    TOO_MANY_AUTH_ERRORS_RFID = 0x07
    TOO_MANY_AUTH_ERRORS_RFID_CLEARED = 0x08
    TOO_MANY_AUTH_ERRORS_FINGERPRINT = 0x09
    TOO_MANY_AUTH_ERRORS_FINGERPRINT_CLEARED = 0x0A
    TOO_MANY_AUTH_ERRORS_PALM = 0x0B
    TOO_MANY_AUTH_ERRORS_PALM_CLEARED = 0x0C
    TOO_MANY_AUTH_ERRORS_FACE_SCAN = 0x0D
    TOO_MANY_AUTH_ERRORS_FACE_SCAN_CLEARED = 0x0E


class OperatingMode(_OpenIntEnum):
    """The operating mode of August's LockOperatingMode record."""

    NORMAL = 0x00
    VACATION = 0x01
    PRIVACY = 0x02
    PASSAGE = 0x03


class JamState(_OpenIntEnum):
    """The jam state of August's LockDeadboltJam record."""

    OCCURS_DURING_LOCKING = 0x00
    OCCURS_DURING_UNLOCKING = 0x01


class CredType(_OpenIntEnum):
    """The cred_type of August's InvalidCredentialEntry and OutOfScheduleCredential."""

    ENTRY_KEYPAD_PINCODE = 0x0000
    ENTRY_KEYPAD_FINGERPRINT = 0x0002
    ENTRY_AUX_KEYPAD_PINCODE = 0x0100
    ENTRY_AUX_KEYPAD_FINGERPRINT = 0x0102
    ENTRY_APPLE_HOMEKEYS_NFC = 0x1001
    ENTRY_SAMSUNG_WALLET_NFC = 0x1101
    ENTRY_GOOGLE_WALLET_NFC = 0x1201
    ENTRY_RFID_CARD_MIFARE_DESFIRE_EV1_NFC = 0x2101
    ENTRY_RFID_CARD_MIFARE_DESFIRE_EV2_NFC = 0x2201
    ENTRY_RFID_CARD_MIFARE_DESFIRE_EV3_NFC = 0x2301
    ENTRY_MATTER_FABRIC_MATTER = 0x3003
    ENTRY_UNKNOWN = 0xFFFF


class OutOfScheduleType(_OpenIntEnum):
    """The violation type of August's OutOfScheduleCredential record."""

    PREMATURE = 0x00
    EXPIRED = 0x01


class MatterEventType(_OpenIntEnum):
    """The event type of August's MatterEvent record."""

    REGISTRATION = 0x00
    FABRIC_ADDED = 0x01
    FABRIC_REMOVED = 0x02


class MatterRegistrationStatus(_OpenIntEnum):
    """The registration status of August's MatterEvent record."""

    OK = 0x00
    FAIL = 0x01
    UNKNOWN = 0xFF


class LockOperationType(_OpenIntEnum):
    """The operation type of August's LockOperationBlame record."""

    LOCK = 0x00
    UNLOCK = 0x01


class AugustLockOperationSource(_OpenIntEnum):
    """The operation source of August's LockOperationBlame record."""

    BLE = 0x01
    KEYPAD = 0x02
    LOCK_BUTTON = 0x03
    AUTORELOCK = 0x04
    MANUAL = 0x05
    MATTER = 0x06
    ZWAVE = 0x07


class LockOperationCredType(IntFlag):
    """The credential types of August's LockOperationBlame and BulkOperation records."""

    PIN = 0x02
    RF_ID = 0x04
    FINGERPRINT = 0x08
    RF_ID_HID = 0x10
    FACE = 0x20
    INSIDE_DOOR_PIN = 0x40
    BLE = 0x80


class LockOperationStatus(_OpenIntEnum):
    """The operation status of August's LockOperationBlame record."""

    SUCCESS = 0x00
    FAIL = 0x01
    LOW_BATTERY = 0x02
    JAMMED = 0x03
    NON_CALIBRATED = 0x04
    TIMEOUT = 0x05
    INVALID_CRED = 0x06
    DISABLED_USER = 0x07
    OUTSIDE_SCHEDULE = 0x08
    NON_ACCESS = 0x09


class BulkOperationType(_OpenIntEnum):
    """The operation type of August's BulkOperation record."""

    USERS_CLEAR = 0x01
    CREDS_CLEAR = 0x02
