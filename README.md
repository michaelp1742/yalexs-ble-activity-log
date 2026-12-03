# yalexs-ble-activity-log

This library decodes the activity log of a Yale or August lock. [yalexs-ble](https://github.com/Yale-Libs/yalexs-ble) passes each GetLog reply to the callbacks registered with `PushLock.register_log_record_callback`, as a `LogRead` whose `reply` holds the reply's bytes. `parse_log_event_packet` decodes that reply into a Python record, given the lock's brand:

```python
from yalexs_ble import LogRead
from yalexs_ble_activity_log import Brand, parse_log_event_packet


async def on_log_record(log_read: LogRead) -> None:
    record = parse_log_event_packet(log_read.reply, Brand.YALE)
    print(record)


push_lock.register_log_record_callback(on_log_record)
```

For an August lock, pass `Brand.AUGUST`. A log_type with no decoder in the brand's numbering gives a plain `LogRecord`, holding `raw` and `log_type`. `parse_log_event_packet` raises `ValueError` for a frame that is not a GetLog reply. A record's lock and door states are this package's own `LockStatus` and `DoorStatus`, which have yalexs-ble's members and values. They keep a value with no name as an `UNKNOWN_xx` member, such as `UNKNOWN_08` for lock state 0x08.
