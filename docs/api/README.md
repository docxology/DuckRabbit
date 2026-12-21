# DuckRabbit stimulus interfaces

Import `duckrabbit` for typed stimulus generation. The [package metadata](../../pyproject.toml)
requires Python 3.11 or later and installs the `duckrabbit` command. The
[standalone guide](../standalone.md) covers checkout and wheel use. The
[package initializer](../../src/duckrabbit/__init__.py) lists the explicit
package-level exports.

## Catalog, parameters and canonical images

| Need | Interface |
| --- | --- |
| Find a stimulus ID | `default_registry.catalog()` lists the taxonomy, including entries without a registered generator. `default_registry.list()` lists registered generator specifications in ID order. [Registry source](../../src/duckrabbit/registry.py) |
| Inspect typed parameters | `duckrabbit.generators.default_parameters(illusion_id)` returns the default parameter instance for an implemented generator. `parameter_schema(parameters)` describes the fields of a parameter dataclass instance. [Defaults](../../src/duckrabbit/generators.py) · [Schema](../../src/duckrabbit/schema.py) |
| Construct an image in memory | `generate(illusion_id, parameters=None, *, seed=0)` uses the default registry. For `visual.duck_rabbit`, the result is an `ImageFrame` with read-only float32 pixels in `[0, 1]`. [Canonical artifacts](../../src/duckrabbit/artifacts.py) |
| Write an encoded file | `duckrabbit.render.render_artifact` accepts an optional `output_dir` and an `OutputSpec`. Its `RenderResult` carries the canonical artifact, a typed manifest and optional media and sidecar paths. File encoding occurs when an output directory is supplied. [Render interface](../../src/duckrabbit/render.py) · [Result types](../../src/duckrabbit/manifest.py) |

Inspect the built-in drawing stimulus dimensions without creating output
files.

```python
from duckrabbit import ImageFrame, generate

frame = generate("visual.duck_rabbit", seed=0)
assert isinstance(frame, ImageFrame)
print(frame.width, frame.height)
```

## Commands and output ownership

`duckrabbit` and `python -m duckrabbit` use the same command parser.
`list` browses the catalog, `describe` shows an entry, `validate` checks
a request and `generate` writes a media file. The
[quickstart](../quickstart.md) describes JSON overrides, optional encoders,
and file and manifest destinations. Use a fresh output directory for
new media. With `--no-overwrite`, generation refuses existing named
outputs.

`read_manifest(path)` reads a normalized manifest payload. Use the
[verification route](../quickstart.md#generate-actual-media-and-decode-it)
to check a generated file against its manifest. The
[native publication workflow](../publication.md#generate-and-audit-a-native-bundle)
creates local figure and manuscript inputs for the typesetter. A rendered
stimulus illustrates its construction. An observed percept requires
separate evidence.
