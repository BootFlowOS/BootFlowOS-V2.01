#!/bin/bash

CACHE="${XDG_CACHE_HOME:-$HOME/.cache}/bootflow-weather"
mkdir -p "$(dirname "$CACHE")"

if [ -s "$CACHE" ]; then
    NOW="$(date +%s)"
    MODIFIED="$(stat -c %Y "$CACHE" 2>/dev/null || echo 0)"

    if [ $((NOW - MODIFIED)) -lt 900 ]; then
        cat "$CACHE"
        exit 0
    fi
fi

RESULT="$(
    curl \
        --connect-timeout 4 \
        --max-time 8 \
        --silent \
        --fail \
        'https://wttr.in/?format=%l:+%C,+%t,+Feels+like+%f,+Humidity+%h,+Wind+%w' \
        2>/dev/null || true
)"

if [ -n "$RESULT" ]; then
    printf '%s\n' "$RESULT" > "$CACHE"
    printf '%s\n' "$RESULT"
elif [ -s "$CACHE" ]; then
    cat "$CACHE"
else
    echo 'Weather unavailable — connect to the internet'
fi
