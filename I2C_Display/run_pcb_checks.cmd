@echo off
rem I2C_Display: refill the copper, then KiCad 9 DRC and copper pictures for both boards.
rem Close KiCad first, then double-click.
setlocal
cd /d "%~dp0"
set "K=%ProgramFiles%\KiCad\9.0\bin"
if exist "%K%\kicad-cli.exe" set "PATH=%K%;%PATH%"
where kicad-cli >nul 2>&1 || ( echo kicad-cli not found. Open the KiCad 9 Command Prompt and run this file there. & pause & exit /b 1 )
set "PY=%K%\python.exe"
if not exist "%PY%" set "PY=python"
for %%P in (I2C_Display_Main I2C_Display_7Seg) do call :check %%P
echo.
echo Done. Tell Claude it has finished.
pause
exit /b 0
:check
pushd "%~1"
if not exist out mkdir out
echo Checking %~1...
"%PY%" "%~dp0refill_zones.py" "%~1.kicad_pcb" > out\refill.log 2>&1
type out\refill.log
kicad-cli pcb drc --severity-all --schematic-parity --format json --units mm -o out\drc.json "%~1.kicad_pcb"
kicad-cli pcb drc --severity-all --schematic-parity --units mm -o out\drc.rpt "%~1.kicad_pcb"
kicad-cli pcb export pos --format csv --units mm --side both -o out\pos.csv "%~1.kicad_pcb"
kicad-cli pcb export svg -l F.Cu,F.SilkS,Edge.Cuts --page-size-mode 2 -o "out\%~1-routed-top.svg" "%~1.kicad_pcb"
kicad-cli pcb export svg -l B.Cu,B.SilkS,Edge.Cuts --mirror --page-size-mode 2 -o "out\%~1-routed-bot.svg" "%~1.kicad_pcb"
popd
exit /b 0
