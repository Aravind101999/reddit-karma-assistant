#!/bin/bash
set -e

echo "=========================================================="
echo " Starting Account 3 (Account_Gamma) Environment"
echo "=========================================================="

echo "[+] Launching Brave Browser with Remote Debugging Port 9222..."
open -a "Brave Browser" --args --remote-debugging-port=9222 "https://www.reddit.com/user/Account_Gamma/"

sleep 2
echo "[✓] Brave Account (Account_Gamma) is active on port 9222."
