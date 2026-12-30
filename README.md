# pcc-electron

The scalar API describes clipboard methods, including their names, arities and async flags. Querying metadata leaves the system clipboard untouched. Running a desktop window requires a separate native host.

## Try it

Use Python 3.11 or later. Install the matching alpha release with
`python -m pip install pcc-electron==0.1.0a0`.

```python
from pcc_electron import clipboardMethodName

assert clipboardMethodName(3) == "writeText"
```

## Workspace renderer

The [workspace profile](workspace/profile.json) supplies `pcc_electron.runtime`
for the [Harness workspace](https://github.com/allstoalls/harness/tree/main/workspace).
It provides desktop renderer bindings and the document transport. The [desktop](desktop) directory owns the parent session and pipe lifecycle.
The workspace and welcome renderer use separate import roots. Keep the sibling
checkouts together and run `python3.15 -I tools/run_workspace.py --verify`
from Harness to check the complete set of package hashes and ABI identifiers.

The parent can use `desktop/pcc_desktop_session.py` to call an owned service
before a document starts. Use `with parent_session(command, env=env, cwd=home)
as post` and call `status, body = post('/query', text)` inside that scope.
The child defines the allowed routes. A parent session keeps its descriptors
private and closes the channel on a partial or timed-out response. Open a
separate `document_session` for a renderer that needs the document pipes.

On the Node side, `withParentService(child, bind, use)` checks the owned
loopback endpoint, calls the application's client factory and gives the
result to `use`. The child shuts down when that operation returns or throws.
Keep the factory and client in the parent process.

## Runtime and tests

The `pcc_electron.runtime` subpackage contains Python modules for the
[Harness welcome renderer](https://github.com/allstoalls/harness). They share
an execution context provided by `pcc_js.runtime`. The package pins compatible
versions where needed. To isolate applications, create separate `Program()`
instances and pass an explicit context to libraries that should share state.

The wheel includes generated Python, metadata and third-party notices.
Installation and execution require no TypeScript compiler. Source paths in the
debug maps use a logical `/sources/` prefix. This release covers a subset of
the upstream APIs. Native PCC execution has separate qualification requirements.

After installing the wheel, run these checks from the repository root.

```sh
python -I tests/test_direct_semantics.py
python -I tests/test_linked_context.py
```

## Source and license

The repository includes TypeScript source under `semantics/` and the
generated Python library. The scalar entry points and dependencies are
listed in `translation/composition.json`. The translation toolchain is
maintained separately. Building a wheel uses the checked-in Python files.
Both the wheel and the Python source distribution exclude TypeScript.

The project's own code is available under the MIT license. Third-party
components retain their original terms. Their notices travel with the
runtime under `runtime/licenses/`.
