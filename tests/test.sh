#!/bin/bash

# Create logs output directory
mkdir -p /logs/verifier

# Run tests and output CTRF JSON report
pytest --ctrf /logs/verifier/ctrf.json /tests/test_outputs.py -rA

# Graded honestly: Output reward based on test status
if [ $? -eq 0 ]; then
  echo "1.0" > /logs/verifier/reward.txt
else
  echo "0.0" > /logs/verifier/reward.txt
fi