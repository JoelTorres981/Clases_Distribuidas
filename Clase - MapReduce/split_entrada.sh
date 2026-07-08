#!/usr/bin/bash
mkdir -p splits
split -n 3 -d --numeric-suffixes=0 entrada.txt splits/part_ --additional-suffix=.txt