#!/bin/bash

OUTPUT="$(sensors 2>/dev/null || true)"

CPU="$(
    printf '%s\n' "$OUTPUT" |
    awk '
      /Package id 0:|Tctl:|CPU Temperature:|Core 0:/ {
        for (i=1; i<=NF; i++) {
          if ($i ~ /^\+[0-9.]+°C$/) {
            gsub(/^\+/, "", $i)
            print $i
            exit
          }
        }
      }
    '
)"

DRIVE="$(
    printf '%s\n' "$OUTPUT" |
    awk '
      /Composite:/ {
        for (i=1; i<=NF; i++) {
          if ($i ~ /^\+[0-9.]+°C$/) {
            gsub(/^\+/, "", $i)
            print $i
            exit
          }
        }
      }
    '
)"

printf 'CPU: %s\n' "${CPU:-Unavailable}"
printf 'Drive: %s\n' "${DRIVE:-Unavailable}"
