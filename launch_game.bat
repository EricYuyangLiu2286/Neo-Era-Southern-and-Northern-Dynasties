@echo off
rem Open Victoria 3 with the launcher playset that uses the NESND MOD folder. Double-click to run.
rem   launch_game.bat          debug mode, main menu (no new game)
rem   launch_game.bat normal   without -debug_mode
rem   launch_game.bat dry      only show the playset and mods; change nothing
rem Engine: deploy\launch_game.py
setlocal
chcp 65001 >nul
set "PYTHONIOENCODING=utf-8"
python "%~dp0deploy\launch_game.py" %1
set "RC=%ERRORLEVEL%"
if not "%RC%"=="0" pause
if /i "%~1"=="dry" pause
exit /b %RC%
