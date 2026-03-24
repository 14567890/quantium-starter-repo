#!/bin/bash

# Increase file descriptor limit
ulimit -n 10240

# Activate virtual environment
source venv/bin/activate

# Run the test suite
pytest test_app.py -v

# Capture exit code
EXIT_CODE=$?

if [ $EXIT_CODE -eq 0 ]; then
    echo "All tests passed!"
    exit 0
else
    echo "Some tests failed!"
    exit 1
fi
