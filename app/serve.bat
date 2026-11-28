@echo off
REM Serves System Design Atlas at http://localhost:8081 with caching off, so updates always show.
cd /d "%~dp0"
where python >nul 2>nul && (python serve.py & goto :eof)
where py >nul 2>nul && (py serve.py & goto :eof)
where npx >nul 2>nul && (start "" http://localhost:8081 & npx --yes http-server -p 8081 -c-1 . & goto :eof)
echo Neither Python nor Node was found. Install one of them and run this again.
pause
