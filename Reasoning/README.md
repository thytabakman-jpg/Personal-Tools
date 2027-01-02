# Reasoning

**For agents entering through this document:** Use the [tool selection guide](Documentation/README.md) to identify the independent tool and its governing specification. [Repository root](../README.md) defines wider ownership.

- [Tools](Tools/): independent reasoning modules and associated monitoring experiments.
- [Core](Core/): shared contracts and portable activation.
- [ICC](ICC/): bounded integration controller.
- [Tests](Tests/): reasoning regression suite.
- [Benchmarks](Benchmarks/): Goal evaluation.
- [Documentation](Documentation/README.md): reasoning specifications, operations and source relationships.

From a checkout, run native imports and `python -m unittest discover -s Tests -q` from this directory. The portable distribution retains this directory's relative paths and module names; no root-level compatibility copy is needed. See [portable refresh](Documentation/Integration/README%20GitHub%20Integration.md).

Repository automation is owned by [Infrastructure](../Infrastructure/README.md).


## Local source navigation

- [Native tools](Tools/README.md): executables and supported-input discovery.
- [Shared core](Core/README.md): common implementation services and consumers.
- [Tool specifications](Documentation/Tool%20Specifications/README.md): governing per-tool definitions.
