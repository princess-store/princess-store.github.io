@echo off
chcp 65001 >nul
cd /d "%~dp0"
title Princess Store - предпросмотр
echo.
echo  Предпросмотр сайта: http://127.0.0.1:8000
echo  Меняйте текст в docs\index.md и сохраняйте (Ctrl+S) - страница обновится сама.
echo  Чтобы остановить - закройте это окно.
echo.
start "" notepad "docs\index.md"
start "" "http://127.0.0.1:8000"
python -m mkdocs serve --livereload
