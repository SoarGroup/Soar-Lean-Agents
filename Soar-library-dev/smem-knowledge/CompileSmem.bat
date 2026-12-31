@echo off
rem Compiles src\ and templates\ into Soar\soar-library\thor-soar\smem-knowledge (see README.md).
setlocal
cd /d "%~dp0"
set "target=..\..\Soar\soar-library\thor-soar\smem-knowledge"
set "out=%TEMP%\smem-knowledge-compiled"
if exist "%out%" rmdir /s /q "%out%"
py -m smem_knowledge_compiler src\smem-knowledge_source.soar "%out%" templates
if errorlevel 1 exit /b 1
rem The library has its own load file, which also loads the start-up memory.
del "%out%\smem-knowledge_source.soar"
copy /y "%out%\*.soar" "%target%"
rmdir /s /q "%out%"
endlocal
