#!/bin/bash
# Usage: ./run.sh [demo]   -> compiles and runs the menu program (or the non-interactive demo)
set -e
mkdir -p out && javac -d out src/loan/*.java
if [ "$1" = "demo" ]; then java -cp out loan.DemoRunner; else java -cp out loan.Main; fi
