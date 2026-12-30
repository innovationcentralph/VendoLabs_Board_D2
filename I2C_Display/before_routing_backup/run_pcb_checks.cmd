@echo off
rem I2C_Display: KiCad 9 DRC and board pictures for both boards. Close the PCB editor first, then double-click.
setlocal
cd /d "%~dp0"
set "K=%ProgramFiles%\KiCad\9.0\bin"
if exist "%K%\kicad-cli.exe" set "PATH=%K%;%PATH%"
where kicad-cli >nul 2>&1 || ( echo kicad-cli not found. Open the KiCad 9 Command Prompt and run this file there. & pause & exit /b 1 )
for %%P in (I2C_Display_Main I2C_Display_7Seg) do call :check %%P
echo.
echo Done. Tell Claude it has finished.
pause
exit /b 0
:check
pushd "%~1"
if not exist out mkdir out
echo Checking %~1...
kicad-cli pcb drc --severity-all --schematic-parity --format json --units mm -o out\drc.json "%~1.kicad_pcb"
kicad-cli pcb drc --severity-all --schematic-parity --units mm -o out\drc.rpt "%~1.kicad_pcb"
kicad-cli pcb export pos --format csv --units mm --side both -o out\pos.csv "%~1.kicad_pcb"
popd
exit /b 0
