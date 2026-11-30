@echo off
setlocal
chcp 65001 > nul
cd /d "%~dp0"
echo =========================================
echo WEBAPP HOA 11 - 5 TRO CHOI - MAY CHU
 echo =========================================
if "%TEACHER_TOKEN%"=="" (
  echo Nhap ma giao vien bi mat. KHONG chia se ma nay cho hoc sinh.
  set /p TEACHER_TOKEN=Ma giao vien (it nhat 12 ky tu): 
)
if "%TEACHER_TOKEN%"=="" (
  echo Ban chua nhap ma. May chu khong bat bang bao cao chi tiet.
)
echo.
echo Tren may chu: http://127.0.0.1:8765/
echo Tren may hoc sinh: http://IP-MAY-CHU:8765/
echo Nhan Ctrl+C de dung may chu.
echo.
py -3 server.py --host 0.0.0.0 --port 8765
if errorlevel 1 python server.py --host 0.0.0.0 --port 8765
pause
