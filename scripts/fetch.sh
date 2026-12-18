#!/bin/sh
# Download the Rutgers Global Snow Lab monthly snow cover extent files into archive/.
set -e
cd "$(dirname "$0")/.."
ua="datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
for f in moncov.nhland.txt moncov.eurasia.txt moncov.namgnld.txt; do
  curl -fsSL -A "$ua" "https://climate.rutgers.edu/snowcover/files/$f" -o "archive/$f"
done
