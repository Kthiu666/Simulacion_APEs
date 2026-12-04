#!/bin/bash
set -e
cd "$(dirname "$0")/python"
python3 main.py
cd ../java
javac *.java
java -Dfile.encoding=UTF-8 Main
rm -f *.class
