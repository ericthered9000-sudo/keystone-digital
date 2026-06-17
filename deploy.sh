#!/bin/bash
# Vercel deploy script for keystone-digital
# The project is under team "ericthered9000-3193s-projects"
# Personal tokens need --scope to deploy to team projects
cd "$(dirname "$0")"
VERCEL_TOKEN=$(cat .vercel-token 2>/dev/null)
if [ -z "$VERCEL_TOKEN" ]; then
  echo "ERROR: .vercel-token file not found"
  exit 1
fi
npx vercel --prod \
  --scope ericthered9000-3193s-projects \
  --token "$VERCEL_TOKEN" \
  --confirm