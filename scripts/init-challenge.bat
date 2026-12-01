@echo off
REM Copyright (c) 2026 Théo Bohard. All rights reserved.
REM Windows. Creates a day package and commits it.

setlocal EnableExtensions

if "%~2"=="" goto usage
if not "%~4"=="" goto usage

set "YEAR=%~1"
set "DAY=%~2"
set "TITLE=%~3"
if "%TITLE%"=="" set "TITLE=Untitled"

set "PAD=0%DAY%"
set "PAD=%PAD:~-2%"

set "ROOT=%~dp0.."
pushd "%ROOT%" || exit /b 1

set "PYTHONPATH=src"
python -m aoc new %YEAR% %DAY% --title "%TITLE%"
if errorlevel 1 goto fail

git add "src/aoc/years/y%YEAR%/day%PAD%" "src/aoc/years/y%YEAR%/__init__.py" "inputs/%YEAR%/.gitkeep"
if errorlevel 1 goto fail

git commit -m "Add %YEAR% day %PAD%" -- "src/aoc/years/y%YEAR%/day%PAD%" "src/aoc/years/y%YEAR%/__init__.py" "inputs/%YEAR%/.gitkeep"
if errorlevel 1 goto fail

popd
exit /b 0

:usage
echo usage: init-challenge.bat ^<year^> ^<day^> [title] 1>&2
exit /b 1

:fail
set "CODE=%ERRORLEVEL%"
popd
exit /b %CODE%
