import time

from pomodoro.models import FocusSlot, PhoneAccessSlot, ShortBreakSlot, TimeSlot
from pomodoro.storage import StorageManager
from pomodoro.utils import log_action


class SlotIterator:
    def __init__(self, slots):
        self._slots = slots
        self._index = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self._index >= len(self._slots):
            raise StopIteration

        slot = self._slots[self._index]
        self._index += 1

        return slot


def completed_slots_generator(slots):
    for slot in slots:
        if slot.completed:
            yield slot


class PomodoroManager:
    def __init__(self, storage=None):
        if storage is None:
            self.storage = StorageManager()
        else:
            self.storage = storage

        self.slots = []

    def __iter__(self):
        return SlotIterator(self.slots)

    @log_action
    def create_plan(
        self,
        focus_minutes=25,
        short_break_minutes=5,
        phone_minutes=10,
        rounds=4,
        phone_access_every=2,
    ):
        self.slots = []

        for round_number in range(1, rounds + 1):
            self.slots.append(FocusSlot(focus_minutes))

            if round_number % phone_access_every == 0:
                self.slots.append(PhoneAccessSlot(phone_minutes))
            else:
                self.slots.append(ShortBreakSlot(short_break_minutes))

    @log_action
    def save_progress(self):
        self.storage.save_json(self.slots)
        self.storage.export_csv(self.slots)

    @log_action
    def load_progress(self):
        data = self.storage.load_json()

        self.slots = []

        for item in data:
            slot = TimeSlot.from_dict(item)
            self.slots.append(slot)

    def get_statistics(self):
        completed = list(filter(lambda slot: slot.completed, self.slots))
        durations = list(map(lambda slot: slot.duration_minutes, completed))
        slot_types = set(map(lambda slot: slot.slot_type, self.slots))

        return {
            "total_slots": len(self.slots),
            "completed_slots": len(completed),
            "completed_minutes": sum(durations),
            "slot_types": sorted(slot_types),
        }

    def run_next_slot(self, fast_mode=False):
        for slot in self.slots:
            if not slot.completed:
                print("\n" + slot.get_message())
                print(f"Duration: {slot.duration_minutes} minute(s)")

                if fast_mode:
                    seconds = 1
                else:
                    seconds = slot.duration_minutes * 60

                self._countdown(seconds)

                slot.mark_completed()
                self.save_progress()

                print("Slot completed and progress saved.\n")

                return True

        print("All slots are already completed.")
        return False

    @staticmethod
    def _countdown(seconds):
        while seconds > 0:
            minutes_left = seconds // 60
            seconds_left = seconds % 60

            print(
                f"Time left: {minutes_left:02d}:{seconds_left:02d}",
                end="\r"
            )

            time.sleep(1)
            seconds -= 1

        print("Time left: 00:00")

    def show_plan(self):
        if not self.slots:
            print("No plan yet. Create or load a plan first.")
            return

        for number, slot in enumerate(self.slots, start=1):
            if slot.completed:
                status = "Done"
            else:
                status = "Not done"

            print(
                f"{number}. {slot.slot_type} | "
                f"{slot.duration_minutes} min | {status}"
            )

    def show_completed_history(self):
        completed = list(completed_slots_generator(self.slots))

        if not completed:
            print("No completed slots yet.")
            return

        for slot in completed:
            print(f"{slot.slot_type} - {slot.duration_minutes} minutes")