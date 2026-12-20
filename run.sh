#!/bin/bash
# Whole pipeline: generate -> send -> score -> track.   Usage: bash run.sh "run name"
cd ~/quest-promptfoo/pipeline
python3 gen_tests.py && npx promptfoo@latest eval -c promptfooconfig-pipeline.yaml -o out.json --no-cache ; python3 track.py out.json "${1:-run}"
