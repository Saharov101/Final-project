from datetime import datetime
from uuid import uuid4


class TimeSlot:
    def __init__(self, duration_minutes, slot_type):
        self._slot_id = str(uuid4())[:8]
        self._duration_minutes = duration_minutes
        self._slot_type = slot_type
        self._completed = False
        self._created_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    @property
    def slot_id(self):
        return self._slot_id

    @property
    def duration_minutes(self):
        return self._duration_minutes

    @property
    def slot_type(self):
        return self._slot_type

    @property
    def completed(self):
        return self._completed

    def mark_completed(self):
        self._completed = True

    def get_message(self):
        return "Timer slot is running."

    def to_dict(self):
        return {
            "slot_id": self._slot_id,
            "duration_minutes": self._duration_minutes,
            "slot_type": self._slot_type,
            "completed": self._completed,
            "created_at": self._created_at,
        }

    @classmethod
    def from_dict(cls, data):
        slot_type = data.get("slot_type")
        duration = int(data.get("duration_minutes", 25))

        if slot_type == "focus":
            slot = FocusSlot(duration)

        elif slot_type == "short_break":
            slot = ShortBreakSlot(duration)

        elif slot_type == "phone_access":
            slot = PhoneAccessSlot(duration)

        else:
            slot = TimeSlot(duration, slot_type)

        slot._slot_id = data.get("slot_id", str(uuid4())[:8])
        slot._completed = bool(data.get("completed", False))
        slot._created_at = data.get(
            "created_at",
            datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        )

        return slot


class FocusSlot(TimeSlot):
    def __init__(self, duration_minutes=25):
        super().__init__(duration_minutes, "focus")

    def get_message(self):
        return "Focus time: phone is locked. Study or work now."


class ShortBreakSlot(TimeSlot):
    def __init__(self, duration_minutes=5):
        super().__init__(duration_minutes, "short_break")

    def get_message(self):
        return "Short break: rest your eyes, but no phone yet."


class PhoneAccessSlot(TimeSlot):
    def __init__(self, duration_minutes=10):
        super().__init__(duration_minutes, "phone_access")

    def get_message(self):
        return "Phone access is allowed now. Use it only during this slot."