import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
import house_service as house


class HouseTests(unittest.TestCase):
    def test_tasks_and_devices(self):
        with tempfile.TemporaryDirectory() as directory, patch.object(house, "DB", Path(directory) / "test.db"):
            house.add_task("Çiçekleri sula", "2026-12-30")
            task = house.tasks()[0]
            house.set_done(task["id"], True)
            self.assertTrue(house.tasks()[0]["done"])
            device = house.devices()[0]
            house.set_device(device["id"], True)
            self.assertTrue(house.devices()[0]["enabled"])
