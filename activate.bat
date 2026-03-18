@echo off
set project_root=%~dp0
set PATH=%project_root%bin;%PATH%
if defined VENV_DIR if exist "%VENV_DIR%\Scripts\activate.bat" call "%VENV_DIR%\Scripts\activate.bat"
if exist "%project_root%\.venv\Scripts\activate.bat" call "%project_root%\.venv\Scripts\activate.bat"
if exist "%project_root%\venv\Scripts\activate.bat" call "%project_root%\venv\Scripts\activate.bat"
if exist "%project_root%\bin\setup-completions.bat" call "%project_root%\bin\setup-completions.bat"
