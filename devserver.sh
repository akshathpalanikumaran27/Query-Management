#!/bin/sh
source .venv/bin/activate
# Use PORT if it's set, otherwise default to 8080
python -u -m flask --app app run -p ${PORT:-8080} --debug
