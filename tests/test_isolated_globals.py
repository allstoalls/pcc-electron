"""Check nested lexical globals in the installed, linked desktop modules."""
import unittest

from pcc_electron.runtime import Program
from pcc_js.linked import linked_calls
from pcc_js.runtime._support import PortableFault


class IsolatedGlobals(unittest.TestCase):
    def test_active_preload_does_not_select_a_process_global(self):
        with linked_calls() as js:
            Program(js.state)

            def main(name, *values):
                return js.call('pcc_electron.runtime', 'runtime/js/electron_main_globals.ts',
                               name, *values)

            def node(name, *values):
                return js.call('pcc_node_runtime.runtime', 'runtime/js/globals.ts', name, *values)

            def same(actual, expected):
                self.assertTrue(js.core('jsSameValue', actual, expected))

            original = main('jsElectronMainGlobalObject')
            outer, inner = js.object(process=js.object()), js.object(process=js.object())

            def inside():
                same(node('jsElectronNodeGlobalObject'), inner)
                same(node('jsElectronNodeGlobalRead', 'process', True),
                     js.core('jsGet', inner, 'process'))
                return js.core('jsUndefined')

            def outside():
                same(main('jsElectronMainGlobalObject'), outer)
                node('jsWithIsolatedGlobal', inner, js.handle(inside))
                same(main('jsElectronMainGlobalObject'), outer)
                return js.core('jsUndefined')

            node('jsWithIsolatedGlobal', outer, js.handle(outside))
            same(main('jsElectronMainGlobalObject'), original)
            with self.assertRaisesRegex(PortableFault, 'not the run-as-Node profile'):
                node('jsElectronNodeGlobalObject')


if __name__ == '__main__':
    unittest.main()
