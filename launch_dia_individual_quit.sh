#!/bin/bash
set -e

echo "=========================================================="
echo " Starting Account 2 (u/Account_Beta) in Dia Browser"
echo "=========================================================="

if curl -sf http://127.0.0.1:9223/json/version >/dev/null 2>&1; then
    echo "[✓] Dia Browser CDP port 9223 is already active."
    exit 0
fi

if pgrep -x "Dia" >/dev/null 2>&1; then
    echo "[*] Gracefully closing existing Dia instance to enable CDP port 9223..."
    osascript -e 'tell application "Dia" to quit' || true
    for i in 1 2 3 4 5; do
        pgrep -x "Dia" >/dev/null 2>&1 || break
        sleep 1
    done
fi

echo "[+] Launching Dia Browser with CDP Port 9223 & AppleScript JS..."
open -a "Dia" --args \
    --remote-debugging-port=9223 \
    --enable-applescript-javascript \
    "https://www.reddit.com/user/Account_Beta/"

for i in 1 2 3 4 5 6; do
    if curl -sf http://127.0.0.1:9223/json/version >/dev/null 2>&1; then
        echo "[✓] Dia Browser (u/Account_Beta) is active on CDP port 9223."
        exit 0
    fi
    sleep 1
done

echo "[!] Warning: Dia launched, waiting for CDP port 9223 timed out."
