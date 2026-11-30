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
        clips = {clip['bewegung'] for clip in self.atlas['beispielclips']}
        for action in self.actions:
            with self.subTest(action=action['id']):
                self.assertTrue(action['gemeinsamer_marker'])
                for side in ('first_person', 'third_person'):
                    self.assertTrue(action[side]['uebertragung'])
                    for profile in action[side]['belegprofile']:
                        self.assertEqual(self.atlas['referenzprofile'][profile]['id'], profile)
                for code in action['projektbestand']:
                    self.assertIn(code, self.atlas['bestandssteckbriefe'])
                if action['beispielclip'] is not None:
                    self.assertIn(action['beispielclip'], clips)

    def test_air_instance_links_and_existing_source_anchors(self):
        instances = {case['instance_id'] for case in self.atlas['luft_einzelfaelle']}
        for profile in self.atlas['referenzprofile'].values():
            for instance in profile.get('observed_instances', []):
                self.assertIn(instance, instances)
        for ref in self.atlas['bestandssteckbriefe'].values():
            doc, anchor = ref.split('#')
            self.assertIn(f'id="{anchor}"', (ROOT / doc).read_text())
