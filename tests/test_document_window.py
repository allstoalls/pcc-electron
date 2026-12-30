from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'desktop'))
from document_window import darwin_document


class DarwinWindow(unittest.TestCase):
    window = dict(width=640, height=480, titleBarStyle='hidden', backgroundColor='#00000000',
                  trafficLightPosition=dict(x=14, y=17), vibrancy='menu', visualEffectState='active',
                  show=False, resizable=False, maximizable=False, fullscreenable=False)

    def test_hidden_title_and_fixed_content(self):
        out = darwin_document(dict(self.window, useContentSize=True))
        self.assertEqual((out['width'], out['height']), (640, 480))
        self.assertEqual(out['window'], dict(full_content=True, controls_origin=[14, 17], minimum=[0, 0],
                                             material='menu', effect='active', resize=False, zoom=False,
                                             fullscreen=False, first_mouse=False, show_on_frame=True))

    def test_inset_primary_window(self):
        out = darwin_document(dict(self.window, titleBarStyle='hiddenInset', minWidth=300,
                                   minHeight=200, acceptFirstMouse=True, vibrancy='sidebar',
                                   resizable=True))['window']
        self.assertEqual(out['minimum'], [300, 200])
        self.assertTrue(out['resize'] and out['first_mouse'])
        self.assertEqual(out['material'], 'sidebar')

    def test_refuse_unbound_options(self):
        for override in [dict(frame=False), dict(center=False), dict(width=True), dict(acceptFirstMouse=1),
                         dict(titleBarStyle='default'), dict(minHeight=481), dict(vibrancy='unknown'),
                         dict(trafficLightPosition=dict(x=-1, y=0))]:
            with self.assertRaises(ValueError):
                darwin_document(self.window | override)


if __name__ == '__main__':
    unittest.main()
