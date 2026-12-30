from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT.parent/'pcc-js')]
from pcc_electron.services import _install, document_services


class HostValues:
    def core(self, key, *values):
        if key == 'jsGet':
            return values[0].get(values[1])
        if key == 'jsTypeof':
            return 'function' if callable(values[0]) else 'undefined'
        if key == 'jsDefine':
            target, name, method = values
            target[name] = method
            return
        raise AssertionError(key)


class ParentBinding(unittest.TestCase):
    def test_only_selected_original_functions_cross_the_boundary(self):
        read = lambda: True
        target = {}
        _install(HostValues(), target, lambda _:dict(read=read,unrelated=object()), ['read'])
        self.assertEqual(target, {'read':read})
        self.assertIs(target['read'], read)

    def test_reject_partial_or_duplicate_methods(self):
        target = {}
        with self.assertRaises(TypeError):
            _install(HostValues(), target, lambda _:dict(read=lambda: True), ['read','missing'])
        self.assertEqual(target, {})
        for names in ([],['a','a'],[''],[None]):
            with self.assertRaises(ValueError):
                with document_services(names, lambda _: target):
                    self.fail()


if __name__ == '__main__':
    unittest.main()
