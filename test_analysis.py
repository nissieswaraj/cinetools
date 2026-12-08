import unittest
from cinetools import analyze

class AnalysisTests(unittest.TestCase):
    def test_scene_dialogue(self):
        result = analyze('INT. ROOM - DAY\n\nMAYA\nHello there.\n\nEXT. ROAD - NIGHT\n\nMAYA\nGoodbye.')
        self.assertEqual(result['scene_count'], 2)
        self.assertEqual(result['dialogue_words'], {'MAYA': 3})
        self.assertEqual(result['scenes'][0]['characters'], ['MAYA'])

    def test_empty(self):
        self.assertEqual(analyze('')['scene_count'], 0)
