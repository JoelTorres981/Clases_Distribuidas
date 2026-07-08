#!/usr/bin/bash
mkdir -p splits
# Dividir el log de acceso en 4 partes indexadas desde 00
split -n 4 -d --numeric-suffixes=0 acceso.log splits/part_ --additional-suffix=.txt
