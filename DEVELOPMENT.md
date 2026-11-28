# Building and publishing openEMS

The `linux-64` matrix builds CPython 3.11–3.15 and requires glibc 2.34 or newer. The package includes the `openEMS` solver, `AppCSXCAD` viewer, and the `openEMS` and `CSXCAD` Python modules. It uses conda-forge's VTK, Qt, and HDF5 packages.

Rerender with `conda smithy rerender`. To build and test locally with the CI container, run `./build-locally.py linux_64_python3.15.____cp315` from the feedstock root. Tests exercise both solver interfaces and check that the viewer's shared libraries resolve without a graphical session.

The workflow publishes tested packages from `main` to `duyhieu/label/conda-forge` when the repository has a `BINSTAR_TOKEN` Actions secret with upload access. To install a published build:

```sh
conda install --strict-channel-priority -c duyhieu/label/conda-forge -c conda-forge openems
```
