@echo off
setlocal EnableExtensions EnableDelayedExpansion
title LaTeX Editor - Environment Setup
color 07

echo.
echo =========================================================
echo       LaTeX Editor - Automated Environment Setup
echo =========================================================
echo This installer will:
echo   1. Verify or install Pandoc [document converter]
echo   2. Verify or install LaTeX / XeLaTeX [PDF engine]
echo   3. Verify or install Node.js ^& npm [JavaScript runtime ^& package manager]
echo   4. Verify or install Python [Python runtime]
echo   5. Pre-install and configure all required LaTeX packages
echo   6. Check [NOT install] optional language runtimes:
echo      - C Compiler [gcc]
echo      - C++ Compiler [g++]
echo      - Java Runtime [java/javac]
echo      - Mermaid CLI [mmdc]
echo =========================================================
echo.

REM Detect Windows Package Manager (winget)
where winget >nul 2>&1
if not errorlevel 1 (
    set "HAS_WINGET=1"
) else (
    set "HAS_WINGET="
)

REM ==========================================
REM [1/6] CHECKING PANDOC
REM ==========================================
echo ==========================================
echo [1/6] CHECKING PANDOC
echo ==========================================

where pandoc >nul 2>&1
if errorlevel 1 (
    if exist "%LOCALAPPDATA%\Programs\Pandoc\pandoc.exe" set "PATH=!PATH!;%LOCALAPPDATA%\Programs\Pandoc"
    if exist "%ProgramFiles%\Pandoc\pandoc.exe" set "PATH=!PATH!;%ProgramFiles%\Pandoc"
    if exist "%LOCALAPPDATA%\Pandoc\pandoc.exe" set "PATH=!PATH!;%LOCALAPPDATA%\Pandoc"
    if exist "%LOCALAPPDATA%\Programs\Quarto\bin\tools\pandoc.exe" set "PATH=!PATH!;%LOCALAPPDATA%\Programs\Quarto\bin\tools"
)

where pandoc >nul 2>&1
if not errorlevel 1 (
    set "PANDOC_VER="
    for /f "tokens=*" %%v in ('pandoc --version 2^>nul') do (
        if not defined PANDOC_VER set "PANDOC_VER=%%v"
    )
    echo   [OK] Pandoc is installed: !PANDOC_VER!
) else (
    echo   [MISSING] Pandoc is not installed.
    if defined HAS_WINGET (
        echo   Installing Pandoc via winget...
        winget install --source winget --exact --id JohnMacFarlane.Pandoc --accept-package-agreements --accept-source-agreements
        if errorlevel 1 echo   [WARN] winget install for Pandoc returned an error.
        if exist "%LOCALAPPDATA%\Programs\Pandoc\pandoc.exe" set "PATH=!PATH!;%LOCALAPPDATA%\Programs\Pandoc"
        if exist "%ProgramFiles%\Pandoc\pandoc.exe" set "PATH=!PATH!;%ProgramFiles%\Pandoc"
        if exist "%LOCALAPPDATA%\Pandoc\pandoc.exe" set "PATH=!PATH!;%LOCALAPPDATA%\Pandoc"
        where pandoc >nul 2>&1
        if not errorlevel 1 (
            echo   [SUCCESS] Pandoc has been installed!
        ) else (
            echo   [NOTE] Please reopen terminal or install Pandoc manually from: https://pandoc.org/installing.html
        )
    ) else (
        echo   [ERROR] Windows Package Manager [winget] was not found.
        echo   Please download Pandoc from: https://pandoc.org/installing.html
    )
)
echo.

REM ==========================================
REM [2/6] CHECKING LATEX (XeLaTeX)
REM ==========================================
echo ==========================================
echo [2/6] CHECKING LATEX [XeLaTeX]
echo ==========================================

where xelatex >nul 2>&1
if errorlevel 1 (
    if exist "%ProgramFiles%\MiKTeX\miktex\bin\x64\xelatex.exe" set "PATH=!PATH!;%ProgramFiles%\MiKTeX\miktex\bin\x64"
    if exist "%LOCALAPPDATA%\Programs\MiKTeX\miktex\bin\x64\xelatex.exe" set "PATH=!PATH!;%LOCALAPPDATA%\Programs\MiKTeX\miktex\bin\x64"
    for /d %%d in (C:\texlive\*) do (
        if exist "%%d\bin\windows\xelatex.exe" set "PATH=%%d\bin\windows;!PATH!"
    )
)

where xelatex >nul 2>&1
if not errorlevel 1 (
    set "XELATEX_VER="
    for /f "tokens=*" %%v in ('xelatex --version 2^>nul') do (
        if not defined XELATEX_VER set "XELATEX_VER=%%v"
    )
    echo   [OK] XeLaTeX is installed: !XELATEX_VER!
) else (
    echo   [MISSING] XeLaTeX is not installed.
    echo   Installing MiKTeX with automated package installation...
    if defined HAS_WINGET (
        winget install --exact --id MiKTeX.MiKTeX --accept-package-agreements --accept-source-agreements
        if errorlevel 1 echo   [WARN] winget install for MiKTeX returned an error.
        if exist "%ProgramFiles%\MiKTeX\miktex\bin\x64\xelatex.exe" set "PATH=!PATH!;%ProgramFiles%\MiKTeX\miktex\bin\x64"
        if exist "%LOCALAPPDATA%\Programs\MiKTeX\miktex\bin\x64\xelatex.exe" set "PATH=!PATH!;%LOCALAPPDATA%\Programs\MiKTeX\miktex\bin\x64"
        where xelatex >nul 2>&1
        if not errorlevel 1 (
            echo   [SUCCESS] MiKTeX [XeLaTeX] installed successfully!
        ) else (
            echo   [NOTE] Please restart your command prompt or install MiKTeX manually from: https://miktex.org/download
        )
    ) else (
        echo   [ERROR] Winget is not available.
        echo   Please download and run the MiKTeX installer from: https://miktex.org/download
    )
)
echo.

REM ==========================================
REM [3/6] CHECKING NODE.JS & NPM
REM ==========================================
echo ==========================================
echo [3/6] CHECKING NODE.JS ^& NPM
echo ==========================================

where node >nul 2>&1
if errorlevel 1 (
    if exist "%ProgramFiles%\nodejs\node.exe" set "PATH=!PATH!;%ProgramFiles%\nodejs"
    if exist "%LOCALAPPDATA%\Programs\nodejs\node.exe" set "PATH=!PATH!;%LOCALAPPDATA%\Programs\nodejs"
    if exist "%APPDATA%\npm" set "PATH=!PATH!;%APPDATA%\npm"
)

where node >nul 2>&1
if not errorlevel 1 (
    set "NODE_VER="
    for /f "tokens=*" %%v in ('node --version 2^>nul') do (
        if not defined NODE_VER set "NODE_VER=%%v"
    )
    set "NPM_VER="
    for /f "tokens=*" %%v in ('npm --version 2^>nul') do (
        if not defined NPM_VER set "NPM_VER=%%v"
    )
    echo   [OK] Node.js is installed: !NODE_VER! [npm: !NPM_VER!]
) else (
    echo   [MISSING] Node.js is not installed.
    if defined HAS_WINGET (
        echo   Installing Node.js LTS via winget...
        winget install --exact --id OpenJS.NodeJS.LTS --accept-package-agreements --accept-source-agreements
        if errorlevel 1 echo   [WARN] winget install for Node.js returned an error.
        if exist "%ProgramFiles%\nodejs\node.exe" set "PATH=!PATH!;%ProgramFiles%\nodejs;%APPDATA%\npm"
        if exist "%LOCALAPPDATA%\Programs\nodejs\node.exe" set "PATH=!PATH!;%LOCALAPPDATA%\Programs\nodejs;%APPDATA%\npm"
        where node >nul 2>&1
        if not errorlevel 1 (
            echo   [SUCCESS] Node.js has been installed successfully!
        ) else (
            echo   [NOTE] Please reopen terminal or install Node.js LTS manually from: https://nodejs.org/
        )
    ) else (
        echo   [INFO] Winget not found. Downloading Node.js LTS installer via PowerShell...
        powershell -NoProfile -Command "[Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12; (New-Object Net.WebClient).DownloadFile('https://nodejs.org/dist/v24.13.0/node-v24.13.0-x64.msi', '%TEMP%\nodejs_installer.msi')"
        if exist "%TEMP%\nodejs_installer.msi" (
            echo   Running Node.js installer silently...
            msiexec /i "%TEMP%\nodejs_installer.msi" /qn /norestart
            if errorlevel 1 (
                echo   [ERROR] Silent Node.js install failed ^(Administrator rights may be required^).
                echo   Please run setup.bat as Administrator or install manually from: https://nodejs.org/
            )
            del "%TEMP%\nodejs_installer.msi" >nul 2>&1
            if exist "%ProgramFiles%\nodejs\node.exe" set "PATH=!PATH!;%ProgramFiles%\nodejs;%APPDATA%\npm"
            where node >nul 2>&1
            if not errorlevel 1 (
                echo   [SUCCESS] Node.js installed!
            ) else (
                echo   [NOTE] Node.js was not verified on PATH. Reopen terminal or install manually from: https://nodejs.org/
            )
        ) else (
            echo   [ERROR] Could not download Node.js installer automatically.
            echo   Please download and install Node.js LTS from: https://nodejs.org/
        )
    )
)
where npm >nul 2>&1
if not errorlevel 1 (
    if exist "%~dp0config\markmap\package.json" (
        if not exist "%~dp0config\markmap\node_modules\markmap-view\dist\browser\index.js" (
            echo   Installing local Markmap Tree View bundle...
            call npm install --prefix "%~dp0config\markmap" --no-audit --no-fund
        )
        if exist "%~dp0config\markmap\node_modules\markmap-view\dist\browser\index.js" (
            echo   [OK] Markmap Tree View offline bundle is ready.
        ) else (
            echo   [WARN] Markmap Tree View bundle installation incomplete. Tree View may be skipped in HTML output.
        )
    )
)
echo.

REM ==========================================
REM [4/6] CHECKING PYTHON
REM ==========================================
echo ==========================================
echo [4/6] CHECKING PYTHON
echo ==========================================

set "PY_BIN="
py -c "import sys" >nul 2>&1
if not errorlevel 1 (
    set "PY_BIN=py"
) else (
    python -c "import sys" >nul 2>&1
    if not errorlevel 1 set "PY_BIN=python"
)

if not defined PY_BIN (
    if exist "%LOCALAPPDATA%\Programs\Python\Launcher\py.exe" set "PATH=!PATH!;%LOCALAPPDATA%\Programs\Python\Launcher"
    for /d %%d in ("%LOCALAPPDATA%\Programs\Python\Python3*") do (
        if exist "%%~d\python.exe" set "PATH=!PATH!;%%~d;%%~d\Scripts"
    )
    for /d %%d in ("%ProgramFiles%\Python3*") do (
        if exist "%%~d\python.exe" set "PATH=!PATH!;%%~d;%%~d\Scripts"
    )
    py -c "import sys" >nul 2>&1
    if not errorlevel 1 (
        set "PY_BIN=py"
    ) else (
        python -c "import sys" >nul 2>&1
        if not errorlevel 1 set "PY_BIN=python"
    )
)

if defined PY_BIN (
    set "PY_VER="
    for /f "tokens=*" %%v in ('!PY_BIN! --version 2^>^&1') do (
        if not defined PY_VER set "PY_VER=%%v"
    )
    echo   [OK] Python is installed: !PY_VER!
) else (
    echo   [MISSING] Python is not installed.
    set "INSTALL_PY="
    set /p "INSTALL_PY=Download and install Python 3.12 now? [Y/N]: "
    if /i "!INSTALL_PY!"=="Y" (
        if defined HAS_WINGET (
            echo   Installing Python 3.12 via winget...
            winget install --exact --id Python.Python.3.12 --accept-package-agreements --accept-source-agreements
            if errorlevel 1 echo   [WARN] winget install for Python returned an error.
            if exist "%LOCALAPPDATA%\Programs\Python\Launcher\py.exe" set "PATH=!PATH!;%LOCALAPPDATA%\Programs\Python\Launcher"
            for /d %%d in ("%LOCALAPPDATA%\Programs\Python\Python3*") do (
                if exist "%%~d\python.exe" set "PATH=!PATH!;%%~d;%%~d\Scripts"
            )
            for /d %%d in ("%ProgramFiles%\Python3*") do (
                if exist "%%~d\python.exe" set "PATH=!PATH!;%%~d;%%~d\Scripts"
            )
            py -c "import sys" >nul 2>&1
            if not errorlevel 1 (
                set "PY_BIN=py"
            ) else (
                python -c "import sys" >nul 2>&1
                if not errorlevel 1 set "PY_BIN=python"
            )
            if defined PY_BIN (
                echo   [SUCCESS] Python has been installed!
            ) else (
                echo   [NOTE] Python was installed. Please reopen terminal if not recognized.
            )
        ) else (
            echo   [ERROR] Windows Package Manager [winget] was not found.
            echo   Please download and install Python from: https://www.python.org/downloads/
            echo   [WARNING] Without Python, the missing TeX package resolver ^(resolve_tex.py^) will not work.
        )
    ) else (
        echo   [WARNING] Python was not installed. The missing TeX package resolver ^(resolve_tex.py^) will not work.
    )
)
if defined PY_BIN (
    !PY_BIN! -c "import matplotlib, numpy" >nul 2>&1
    if not errorlevel 1 (
        echo   [OK] Matplotlib and NumPy: READY - Python code fences can generate plots
    ) else (
        echo   [OPTIONAL] Matplotlib/NumPy: NOT INSTALLED
        echo              To enable Python plots, run: !PY_BIN! -m pip install numpy matplotlib
    )
)
echo.

REM ==========================================
REM [5/6] CONFIGURING LATEX PACKAGES
REM ==========================================
echo ==========================================
echo [5/6] CONFIGURING LATEX PACKAGES
echo ==========================================

where initexmf >nul 2>&1
if errorlevel 1 (
    if exist "%ProgramFiles%\MiKTeX\miktex\bin\x64\initexmf.exe" set "PATH=!PATH!;%ProgramFiles%\MiKTeX\miktex\bin\x64"
    if exist "%LOCALAPPDATA%\Programs\MiKTeX\miktex\bin\x64\initexmf.exe" set "PATH=!PATH!;%LOCALAPPDATA%\Programs\MiKTeX\miktex\bin\x64"
)

where tlmgr >nul 2>&1
if errorlevel 1 (
    for /d %%d in (C:\texlive\*) do (
        if exist "%%d\bin\windows\tlmgr.bat" set "PATH=%%d\bin\windows;!PATH!"
    )
)

set "CONFIGURED_PACKAGES=0"

where initexmf >nul 2>&1
if not errorlevel 1 (
    echo   [INFO] Configuring MiKTeX automatic on-the-fly package installation...
    initexmf --set-config-value [MPM]AutoInstall=1 >nul 2>&1
    echo   [OK] Automatic package installation is enabled. MiKTeX will not block on missing packages!
    
    echo   [INFO] Updating MiKTeX package database...
    mpm --update-db >nul 2>&1
    echo   [INFO] Pre-installing packages used by Reference Notes template...
    set "MIKTEX_PKGS=geometry fancyhdr mathtools amsmath amscls amsfonts cancel mhchem physics mathrsfs fontspec xcolor etoolbox microtype parskip setspace lm tex-gyre babel soul newunicodechar graphics float placeins pgf pgfplots tools booktabs multirow caption fvextra circuitikz siunitx algorithms algorithmicx chemfig listings enumitem tcolorbox adjustbox tikz-cd hyperref bookmark xurl zref l3packages"
    for %%p in (!MIKTEX_PKGS!) do (
        mpm --install=%%p >nul 2>&1
        if errorlevel 1 echo   [WARN] MiKTeX could not install package: %%p
    )
    echo   [OK] Package pre-installation completed.
    set "CONFIGURED_PACKAGES=1"
)

where tlmgr >nul 2>&1
if not errorlevel 1 (
    echo   [INFO] Detected TeX Live package manager [tlmgr].
    echo   [INFO] Checking installed TeX Live packages...
    call tlmgr list --only-installed >nul 2>&1
    if errorlevel 1 (
        echo   [WARN] Could not read installed TeX Live packages. Run tlmgr list --only-installed for details.
    ) else (
        echo   [OK] TeX Live packages verified.
    )
    set "CONFIGURED_PACKAGES=1"
)

if "!CONFIGURED_PACKAGES!"=="0" (
    where xelatex >nul 2>&1
    if not errorlevel 1 (
        echo   [OK] XeLaTeX is present. Default distribution packages will be used.
    ) else (
        echo   [NOTE] Packages will be configured once LaTeX is installed.
    )
)
echo.

REM ==========================================
REM [6/6] CHECKING OPTIONAL LANGUAGE RUNTIMES
REM (These are NOT installed automatically)
REM ==========================================
echo ==========================================
echo [6/6] CHECKING OPTIONAL LANGUAGE RUNTIMES
echo [These are NOT installed automatically]
echo ==========================================

REM --- C Compiler Check ---
where gcc >nul 2>&1
if not errorlevel 1 (
    set "GCC_VER="
    for /f "tokens=*" %%v in ('gcc --version 2^>nul') do (
        if not defined GCC_VER set "GCC_VER=%%v"
    )
    echo   [INSTALLED] C Compiler: !GCC_VER!
) else (
    echo   [OPTIONAL] C Compiler [gcc] is NOT installed.
    echo              Only needed if you execute ```c code fences in Markdown.
)

REM --- C++ Compiler Check ---
where g++ >nul 2>&1
if not errorlevel 1 (
    set "GPP_VER="
    for /f "tokens=*" %%v in ('g++ --version 2^>nul') do (
        if not defined GPP_VER set "GPP_VER=%%v"
    )
    echo   [INSTALLED] C++ Compiler: !GPP_VER!
) else (
    echo   [OPTIONAL] C++ Compiler [g++] is NOT installed.
    echo              Only needed if you execute ```cpp code fences in Markdown.
)

REM --- Java Check ---
where java >nul 2>&1
if not errorlevel 1 (
    set "JV_VER="
    for /f "tokens=*" %%v in ('java -version 2^>^&1 ^| findstr /i "version"') do (
        if not defined JV_VER set "JV_VER=%%v"
    )
    where javac >nul 2>&1
    if not errorlevel 1 (
        echo   [INSTALLED] Java: !JV_VER! [javac compiler available]
    ) else (
        echo   [INSTALLED] Java: !JV_VER! [javac not found; JDK 11+ required to run .java without javac]
    )
) else (
    echo   [OPTIONAL] Java is NOT installed.
    echo              Only needed if you execute ```java code fences in Markdown.
)

REM --- Mermaid CLI Check ---
where mmdc >nul 2>&1
if errorlevel 1 (
    if exist "%APPDATA%\npm\mmdc.cmd" set "PATH=!PATH!;%APPDATA%\npm"
)
where mmdc >nul 2>&1
if not errorlevel 1 (
    set "MMDC_VER="
    for /f "tokens=*" %%v in ('mmdc --version 2^>nul') do (
        if not defined MMDC_VER set "MMDC_VER=%%v"
    )
    echo   [INSTALLED] Mermaid CLI [mmdc]: !MMDC_VER!
) else (
    echo   [OPTIONAL] Mermaid CLI [mmdc] is NOT installed.
    echo              Only needed if you execute ```mermaid code fences in Markdown.
    echo              To install if desired: npm install -g @mermaid-js/mermaid-cli
)
echo.

REM =========================================================
REM SETUP SUMMARY
REM =========================================================
echo =========================================================
echo                   SETUP COMPLETE
echo =========================================================
where pandoc >nul 2>&1
set "PANDOC_OK=%errorlevel%"
where xelatex >nul 2>&1
set "XELATEX_OK=%errorlevel%"
where node >nul 2>&1
set "NODE_OK=%errorlevel%"
set "PYTHON_OK=1"
py -c "import sys" >nul 2>&1
if not errorlevel 1 (
    set "PYTHON_OK=0"
) else (
    python -c "import sys" >nul 2>&1
    if not errorlevel 1 set "PYTHON_OK=0"
)

if "%PANDOC_OK%"=="0" if "%XELATEX_OK%"=="0" if "%NODE_OK%"=="0" if "%PYTHON_OK%"=="0" (
    color 0A
    echo Core requirements are READY! You can now convert Markdown to PDF and HTML.
    echo.
    echo To compile notes:
    echo   - Drag and drop your .md or .txt file onto compile.bat
    echo   - Or run: compile.bat your_notes.md
    echo.
    echo To verify the full test suite:
    echo   compile.bat documentation\compiled-fence-test.md
) else (
    color 0E
    echo Setup encountered pending items.
    if not "%PANDOC_OK%"=="0" echo - Pandoc could not be verified on PATH.
    if not "%XELATEX_OK%"=="0" echo - XeLaTeX could not be verified on PATH.
    if not "%NODE_OK%"=="0" echo - Node.js could not be verified on PATH.
    if not "%PYTHON_OK%"=="0" echo - Python could not be verified on PATH.
    echo Please restart your command prompt or install missing tools manually.
)
echo.
pause