"""Bind original application operations inside a scoped desktop renderer."""

from contextlib import contextmanager


def _install(js, target, factory, names):
    source = factory(js)
    # Resolve the whole set before changing the receiver. A missing method
    # cannot leave a partially activated application.
    methods = []
    for name in names:
        value = js.core('jsGet', source, name)
        if js.core('jsTypeof', value) != 'function':
            raise TypeError(f'Expected a callable desktop operation for {name}')
        methods.append((name, value))
    for name, method in methods:
        js.core('jsDefine', target, name, method)


@contextmanager
def document_services(names, factory):
    """Install a parent binding for one application and dispose its context on exit.

    The factory runs inside the desktop main world. It returns the actual
    application's operations object. The preload keeps ownership of IPC.
    """
    names = tuple(names)
    if (not names or not all(isinstance(name, str) and name for name in names)
            or len(set(names)) != len(names) or not callable(factory)):
        raise ValueError('Expected named operations and a desktop service factory')

    from pcc_js.linked import linked_calls
    from .runtime import Program

    with linked_calls(entry_mode=True) as js:
        Program(js.state)

        def bridge(name, *values):
            return js.call('pcc_electron.runtime', 'runtime/js/browser_replay.ts', name, *values)

        def install(target):
            _install(js, target, factory, names)

        for name in names:
            bridge('jsBrowserReplayAdmitOperation', name)
        previous = bridge('jsBrowserReplaySwapHostServices', js.handle(install))
        try:
            yield js.state
        finally:
            bridge('jsBrowserReplaySwapHostServices', previous)
