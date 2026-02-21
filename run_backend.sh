#!/bin/bash
echo "🚀 Starting Enterprise Intelligence Engine — Backend"
cd backend
pip install -r requirements.txt --quiet
uvicorn app.main:app --reload --port 8000
