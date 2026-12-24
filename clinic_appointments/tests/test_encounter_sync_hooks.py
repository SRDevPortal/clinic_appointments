from unittest import TestCase

from clinic_appointments import hooks


class EncounterSyncHooksTests(TestCase):
    def test_one_sync_per_insert_update_or_submit(self):
        sync = "clinic_appointments.api.encounter_sync.create_or_update_clinic_appointment_from_encounter"
        events = hooks.doc_events["Patient Encounter"]
        for sequence in (("after_insert", "on_update"), ("on_update",), ("on_update", "on_submit")):
            with self.subTest(sequence=sequence):
                self.assertEqual(sum(events.get(event) == sync for event in sequence), 1)
