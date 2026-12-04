@echo off
setlocal
set "CL=%CL% /DBOOST_ALL_NO_LIB /D_WIN32_WINNT=0x0601 /DNOMINMAX"

for %%C in (fparser CSXCAD openEMS QCSXCAD AppCSXCAD) do (
    cmake -G Ninja -S "%%C" -B "build/%%C" ^
        -DCMAKE_BUILD_TYPE=Release ^
        -DCMAKE_INSTALL_PREFIX="%LIBRARY_PREFIX%" ^
        -DCMAKE_PREFIX_PATH="%LIBRARY_PREFIX%" ^
        -DCMAKE_WINDOWS_EXPORT_ALL_SYMBOLS=ON ^
        -DFPARSER_ROOT_DIR="%LIBRARY_PREFIX%" ^
        -DCSXCAD_ROOT_DIR="%LIBRARY_PREFIX%" ^
        -DQCSXCAD_ROOT_DIR="%LIBRARY_PREFIX%" ^
        -DHDF5_ROOT="%LIBRARY_PREFIX%" ^
        -DTinyXML_ROOT_DIR="%LIBRARY_PREFIX%"
    if errorlevel 1 exit /b 1
    cmake --build "build/%%C" --parallel 2
    if errorlevel 1 exit /b 1
    cmake --install "build/%%C"
    if errorlevel 1 exit /b 1
)

set "OPENEMS_INSTALL_PATH=%LIBRARY_PREFIX%"
set "CSXCAD_INSTALL_PATH=%LIBRARY_PREFIX%"
set "OPENEMS_NOSCM=1"
set "CSXCAD_NOSCM=1"
"%PYTHON%" -m pip install --no-build-isolation --no-deps --no-index ./CSXCAD/python
if errorlevel 1 exit /b 1
"%PYTHON%" -m pip install --no-build-isolation --no-deps --no-index ./openEMS/python
if errorlevel 1 exit /b 1
