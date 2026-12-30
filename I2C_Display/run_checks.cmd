@echo off
rem I2C_Display: download datasheets, then run KiCad 9 ERC, netlist, BOM and PDF for both boards.
rem Double-click this file, or run it from any command prompt.
setlocal
cd /d "%~dp0"
set "K=%ProgramFiles%\KiCad\9.0\bin"
if exist "%K%\kicad-cli.exe" set "PATH=%K%;%PATH%"
where kicad-cli >nul 2>&1 || ( echo kicad-cli not found. Open the KiCad 9 Command Prompt and run this file there. & pause & exit /b 1 )
set "M=I2C_Display_Main\datasheets"
set "D=I2C_Display_7Seg\datasheets"
if not exist "%M%" mkdir "%M%"
if not exist "%D%" mkdir "%D%"
echo Downloading datasheets...
call :get "%M%\TCA9548APWR.pdf"     "https://www.ti.com/lit/ds/symlink/tca9548a.pdf"
call :get "%M%\XC6206P332MR-G.pdf"  "https://www.mikrocontroller.net/attachment/361364/XC6206.pdf"
call :get "%M%\AO3401A.pdf"         "https://aosmd.com/sites/default/files/res/data_sheets/AO3401A.pdf"
call :get "%M%\SRV05-4.pdf"         "https://wmsc.lcsc.com/wmsc/upload/file/pdf/v2/lcsc/2405081538_MSKSEMI-SRV05-4_C2836319.pdf"
call :get "%M%\SMAJ5.0A.pdf"        "https://www.farnell.com/datasheets/3765774.pdf"
call :get "%M%\1206L110THYR.pdf"    "https://datasheet.octopart.com/1206L050YR-Littelfuse-datasheet-130008768.pdf"
call :get "%D%\HT16K33A-20SOP.pdf"  "https://datasheet.lcsc.com/datasheet/pdf/0251e45b1e1dd818576e494fad206256.pdf?productCode=C5444733"
call :get "%D%\KW4-56NCLB-P.pdf"    "https://cdn-shop.adafruit.com/datasheets/865datasheet.pdf"
for %%P in (I2C_Display_Main I2C_Display_7Seg) do call :check %%P
echo.
echo Done. Tell Claude it has finished.
pause
exit /b 0

:get
curl.exe -sSL --fail -A "Mozilla/5.0" -o "%~1" "%~2"
if errorlevel 1 ( echo   FAILED %~nx1 & if exist "%~1" del "%~1" & exit /b 0 )
findstr /b /c:"%%PDF" "%~1" >nul 2>&1
if errorlevel 1 ( echo   NOT A PDF %~nx1 & del "%~1" & exit /b 0 )
echo   ok %~nx1
exit /b 0

:check
pushd "%~1"
if not exist out mkdir out
echo Checking %~1...
kicad-cli sch erc --severity-all --format json --units mm -o out\erc.json "%~1.kicad_sch"
kicad-cli sch erc --severity-all --units mm -o out\erc.rpt "%~1.kicad_sch"
kicad-cli sch export netlist -o "out\%~1.net" "%~1.kicad_sch"
kicad-cli sch export bom -o out\bom.csv --fields "Reference,Value,Footprint,LCSC,MPN,Manufacturer,${QUANTITY},${DNP}" --labels "Designator,Value,Footprint,LCSC,MPN,Manufacturer,Qty,DNP" --group-by "Value,Footprint,LCSC" --ref-range-delimiter "" "%~1.kicad_sch"
kicad-cli sch export pdf -o "out\%~1.pdf" "%~1.kicad_sch"
popd
exit /b 0
