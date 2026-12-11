@echo off
chcp 65001 >nul
cd /d "%~dp0"
title Princess Store - публикация
echo.
echo  Публикую изменения...
git add -A
git commit -q -m "Правка текста"
git pull -q --rebase origin main
git push -q origin main
if errorlevel 1 (
  echo.
  echo  Не получилось опубликовать. Напишите Claude, он поможет.
) else (
  echo.
  echo  Готово! Через 1-2 минуты изменения будут на https://princess-store.github.io/
)
echo.
pause
