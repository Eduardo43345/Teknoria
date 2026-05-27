@echo off
SET BINDIR=%~dp0
cd /d "%BINDIR%"
java -Xmx4G -Xms2G -jar server.jar nogui
pause
