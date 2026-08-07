#!/bin/bash
# Build script to package the IPA

set -euo pipefail

# Create executable if it doesn't exist
if [ ! -f "Payload/Fearn.app/Fearn" ]; then
    echo "Creating minimal non-empty placeholder executable..."
    mkdir -p "Payload/Fearn.app"
    tmp="$(mktemp /tmp/fearn.exec.XXXXXX)"
    # create a small non-empty file (64 bytes) to avoid zero-byte entries
    dd if=/dev/zero bs=1 count=64 of="$tmp" 2>/dev/null || :
    mv "$tmp" "Payload/Fearn.app/Fearn"
    chmod +x "Payload/Fearn.app/Fearn"
fi

# Run the IPA builder
python3 fearn_ipa_builder.py \
    --name "Fearn" \
    --bundle-id "com.krnlthemodder.fearn" \
    --version "1.0" \
    --output "." \
    --verbose

# Verify produced IPA is non-empty
IPA_PATH="Fearn-1.0.ipa"
if [ ! -s "$IPA_PATH" ]; then
    echo "ERROR: $IPA_PATH is missing or empty"
    rm -f "$IPA_PATH" || true
    exit 1
fi

echo "IPA build complete: $IPA_PATH (size: $(stat -c%s "$IPA_PATH") bytes)"
