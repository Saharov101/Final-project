import os
import shutil
import unittest

from pomodoro.manager import PomodoroManager, completed_slots_generator
from pomodoro.models import FocusSlot, PhoneAccessSlot, ShortBreakSlot
from pomodoro.storage import StorageManager
from pomodoro.utils import validate_duration


class TestPomodoroProject(unittest.TestCase):
    def setUp(self):
        self.test_folder = "test_data"
        self.storage = StorageManager(self.test_folder)
        self.manager = PomodoroManager(self.storage)

    def tearDown(self):
        if os.path.exists(self.test_folder):
            shutil.rmtree(self.test_folder)

    def test_duration_validation_true(self):
        self.assertTrue(validate_duration("25"))

    def test_duration_validation_false(self):
        self.assertFalse(validate_duration("abc"))

    def test_create_plan_length(self):
        self.manager.create_plan(rounds=4)
        self.assertEqual(len(self.manager.slots), 8)

    def test_phone_access_every_two_focus_slots(self):
        self.manager.create_plan(rounds=4, phone_access_every=2)

        phone_slots = []

        for slot in self.manager.slots:
            if slot.slot_type == "phone_access":
                phone_slots.append(slot)

        self.assertEqual(len(phone_slots), 2)

    def test_polymorphism_messages(self):
        slots = [FocusSlot(), ShortBreakSlot(), PhoneAccessSlot()]

        messages = []

        for slot in slots:
            messages.append(slot.get_message())

        self.assertEqual(len(set(messages)), 3)

    def test_save_and_load_progress(self):
        self.manager.create_plan(rounds=2)
        self.manager.slots[0].mark_completed()
        self.manager.save_progress()

        new_manager = PomodoroManager(self.storage)
        new_manager.load_progress()

        self.assertTrue(new_manager.slots[0].completed)

    def test_completed_generator(self):
        self.manager.create_plan(rounds=2)
        self.manager.slots[0].mark_completed()

        completed = list(completed_slots_generator(self.manager.slots))

        self.assertEqual(len(completed), 1)


if __name__ == "__main__":
    unittest.main()