"""Integration check for installed direct Python renderer packages."""
import importlib
import json
from pathlib import Path
import unittest
import uuid

from pcc_js.runtime._support import _Cell, _Vector
from pcc_node_runtime.runtime import Program


def symbols(package, unit):
    runtime = importlib.import_module(package + '.runtime')
    metadata = json.loads(Path(runtime.__file__).with_name('_source_map.json').read_bytes())
    return {row['symbol'].rsplit('_', 1)[0]: row for row in metadata['symbols'] if row['unit'] == unit}


def resolve(row):
    return getattr(importlib.import_module(row['python_module']), row['python_name'])


class NodeUUIDTest(unittest.TestCase):
    def test_compatibility_imports_reuse_node_functions(self):
        unit = 't2p_rt_electron_node_uuid_ts'
        self.assertEqual(symbols('pcc_electron', unit), {})
        node = symbols('pcc_node_runtime', unit)
        self.assertIn('jsElectronNodeRandomUUID', node)
        for row in node.values():
            self.assertTrue(row['python_module'].startswith('pcc_node_runtime.runtime.'))
            old = row['python_module'].replace('pcc_node_runtime.', 'pcc_electron.', 1)
            self.assertIs(getattr(importlib.import_module(old), row['python_name']), resolve(row))

    def test_node_program_can_call_both_uuid_paths(self):
        core = symbols('pcc_js', 't2p_rt_core_ts')
        node = symbols('pcc_node_runtime', 't2p_rt_electron_node_uuid_ts')
        with Program() as program:
            ctx = program.context
            with ctx._heap.frame(ctx, ()) as roots:
                def call(name, *args):
                    function = resolve(core[name])
                    return roots.keep(function(ctx, *map(_Cell, args)))

                function = roots.keep(resolve(node['jsElectronNodeRandomUUID'])(ctx))
                undefined = call('jsUndefined')
                options = call('jsObjectNew')
                call('jsDefine', options, 'disableEntropyCache', call('jsBoolean', True))
                results = []
                for args in ([], [options]):
                    vector = _Cell(_Vector([_Cell(arg) for arg in args], len(args)))
                    value = call('jsCall', function, undefined, vector)
                    result = uuid.UUID(call('jsToString', value))
                    self.assertEqual(result.version, 4)
                    self.assertEqual(result.variant, uuid.RFC_4122)
                    results.append(result)
                self.assertNotEqual(*results)


if __name__ == '__main__':
    unittest.main()
