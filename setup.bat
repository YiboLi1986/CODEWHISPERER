@echo off

REM Create backend directory structure
mkdir backend
mkdir backend\src
mkdir backend\src\services
mkdir backend\src\services\data
mkdir backend\src\services\data_io
mkdir backend\src\services\llm
mkdir backend\config
mkdir backend\tests

REM Create frontend directory structure
mkdir frontend
mkdir frontend\src
mkdir frontend\config

REM Create .vscode directory for VSCode settings
mkdir .vscode

REM Create .github directory for GitHub Actions and workflows
mkdir .github

REM Create docs directory for documentation
mkdir docs

REM Create root-level files (README, setup.py, etc.)
echo # CodeWhisperer > README.md
echo {} > .gitignore
echo {} > setup.py
echo {} > LICENSE
echo {} > Dockerfile

REM Notify that the structure has been created
echo Subdirectory structure has been created inside CodeWhisperer!
pause

