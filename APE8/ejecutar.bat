@echo off
cd /d "%~dp0python"
python main.py
cd ..\java
javac *.java
java -Dfile.encoding=UTF-8 Main
del *.class
