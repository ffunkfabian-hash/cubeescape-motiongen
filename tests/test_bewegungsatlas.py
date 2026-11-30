"""Keep the stable movement IDs and their cross-perspective references usable."""
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class BewegungsatlasTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.atlas = json.loads((ROOT / 'data/bewegungsatlas.json').read_text())
        cls.actions = cls.atlas['bewegungen']

    def test_movement_ids_and_reference_targets(self):
        ids = [action['id'] for action in self.actions]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertIn('d2-ground-slide-travel', ids)
        for action in self.actions:
            with self.subTest(action=action['id']):
                for side in ('first_person', 'third_person'):
                    self.assertIsInstance(action[side]['belegprofile'], list)
                    for profile in action[side]['belegprofile']:
                        self.assertEqual(self.atlas['referenzprofile'][profile]['id'], profile)
                for code in action['projektbestand']:
                    self.assertIn(code, self.atlas['bestandssteckbriefe'])

    def test_published_reference_contains_only_portable_observations(self):
        for action in self.actions:
            self.assertNotIn('beispielclip', action)
            for side in ('first_person', 'third_person'):
                self.assertNotIn('uebertragung', action[side])
        for profile in self.atlas['referenzprofile'].values():
            self.assertTrue(profile['status'])
            self.assertTrue(profile['notes'])
            self.assertNotIn('acceptance', profile)
            if profile['source_url'] is not None:
                self.assertTrue(profile['source_url'].startswith('https://'))

    def test_air_instance_links_and_existing_source_anchors(self):
        instances = {case['instance_id'] for case in self.atlas['luft_einzelfaelle']}
        for profile in self.atlas['referenzprofile'].values():
            for instance in profile.get('observed_instances', []):
                self.assertIn(instance, instances)
        for ref in self.atlas['bestandssteckbriefe'].values():
            doc, anchor = ref.split('#')
            self.assertIn(f'id="{anchor}"', (ROOT / doc).read_text())
