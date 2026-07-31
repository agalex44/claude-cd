#!/bin/bash
set -e
API="http://localhost:8000/hooks/claude/stop"
cat <<EOF > payload.json
{
  "session": {"id": "test-12345"},
  "transcript": "User: Start a new feature to send email notifications.\nAssistant: Plan: 1) create API endpoint 2) add worker 3) tests...",
  "metadata": {"project": "my-app"}
}
EOF

curl -X POST "$API" -H "Content-Type: application/json" -d @payload.json
