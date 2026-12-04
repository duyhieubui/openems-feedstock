"""Exercise both bindings and the installed command-line solver."""

import os
from importlib.metadata import version
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory

import h5py
import numpy as np
from CSXCAD import ContinuousStructure
from openEMS.openEMS import openEMS

assert version("openEMS") == "0.37.0"
assert version("CSXCAD") == "0.7.0"
print(h5py.version.info)

if os.name == "nt":
    import ctypes

    assert shutil.which("AppCSXCAD.exe")
    ctypes.WinDLL(str(Path(sys.prefix, "Library", "bin", "QCSXCAD.dll")))

def python_solver(work):
    csx = ContinuousStructure()
    grid = csx.GetGrid()
    grid.SetDeltaUnit(1e-3)
    for axis in "xyz":
        grid.SetLines(axis, np.arange(-5, 6))

    fdtd = openEMS(NrTS=20)
    fdtd.SetCSX(csx)
    fdtd.SetGaussExcite(1e9, 0.5e9)
    fdtd.SetBoundaryCond(["PEC"] * 6)
    fdtd.AddLumpedPort(1, 50, [0, 0, -1], [0, 0, 1], "z", excite=1)
    fdtd.Write2XML(str(Path(work, "smoke.xml")))
    # The Python solver changes the working directory during Run().
    cwd = os.getcwd()
    try:
        fdtd.Run(work, verbose=0, numThreads=1)
    finally:
        os.chdir(cwd)


if len(sys.argv) == 2:
    python_solver(sys.argv[1])
else:
    with TemporaryDirectory() as work:
        python_run = Path(work, "python")
        cli_run = Path(work, "cli")
        python_run.mkdir()
        cli_run.mkdir()
        # The Python binding can keep output handles open until process exit.
        subprocess.run([sys.executable, __file__, str(python_run)], check=True)
        assert (python_run / "port_ut_1").stat().st_size > 0
        shutil.copyfile(python_run / "smoke.xml", cli_run / "smoke.xml")
        subprocess.run(["openEMS", "smoke.xml", "--numThreads=1"], cwd=cli_run, check=True)
        assert (cli_run / "port_ut_1").stat().st_size > 0
