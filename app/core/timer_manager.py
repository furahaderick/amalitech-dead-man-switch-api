from threading import Timer

timers = {}


def cancel_timer(device_id: str):
    timer = timers.get(device_id)

    if timer:
        timer.cancel()
        timers.pop(device_id, None)


def start_timer(device_id: str, timeout: int, cb):
    cancel_timer(device_id)

    timer = Timer(timeout, cb, args=[device_id])
    timer.start()
    timers[device_id] = timer
