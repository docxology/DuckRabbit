# DuckRabbit stimulus interface guide maintenance

Follow the [documentation guidance](../AGENTS.md) and
[module ownership guide](../architecture.md). Verify the package export
surface in [the initializer](../../src/duckrabbit/__init__.py), the exact
CLI options in [the parser](../../src/duckrabbit/cli.py), and result types in
the owning module.

Keep in-memory stimulus generation, file encoding, manifest readback and
manuscript staging distinct. Use the built-in drawing example for this guide.
Refer readers to the [quickstart](../quickstart.md) and
[publication workflow](../publication.md) for local verification and
output ownership.
