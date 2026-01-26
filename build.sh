# Render Build Script
# This script runs during the build phase on Render

#!/usr/bin/env bash
set -o errexit

pip install -r requirements.txt

# Train the model if it doesn't exist
python train_model.py
