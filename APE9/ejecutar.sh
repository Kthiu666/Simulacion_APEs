#!/bin/bash
cd "$(dirname "$0")/python" && python3 main.py
cd ../java && javac Main.java && java Main
