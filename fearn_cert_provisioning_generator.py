def generate_mobileprovision(verbose=False):
    """Generate a self‑signed provisioning profile using provided metadata."""

    os.makedirs("certs", exist_ok=True)

    # Use your real dates (still self‑signed)
    creation_str = "2026-05-27T01:37:53Z"
    expiration_str = "2027-05-27T01:37:53Z"

    uuid_str = "b7247b11-7f1b-4abd-b919-b9279008b6b3"
    team_id = "Z4CG26LBT9"
    app_id = "cn.com.iSmart.Pro"
    name = "iSmartPro2027"

    profile_content = f"""<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>AppIDName</key>
    <string>{name}</string>

    <key>AppIdentifierPrefix</key>
    <array>
        <string>{team_id}</string>
    </array>

    <key>CreationDate</key>
    <date>{creation_str}</date>

    <key>Platform</key>
    <array>
        <string>iOS</string>
        <string>xrOS</string>
        <string>visionOS</string>
    </array>

    <key>Entitlements</key>
    <dict>
        <key>application-identifier</key>
        <string>{team_id}.{app_id}</string>

        <key>get-task-allow</key>
        <false/>

        <key>keychain-access-groups</key>
        <array>
            <string>{team_id}.*</string>
            <string>com.apple.token</string>
        </array>

        <key>aps-environment</key>
        <string>production</string>

        <key>developer.team-identifier</key>
        <string>{team_id}</string>

        <key>developer.associated-domains</key>
        <array>
            <string>*</string>
        </array>

        <key>networking.wifi-info</key>
        <true/>
    </dict>

    <key>ExpirationDate</key>
    <date>{expiration_str}</date>

    <key>Name</key>
    <string>{name}</string>

    <key>TeamIdentifier</key>
    <array>
        <string>{team_id}</string>
    </array>

    <key>UUID</key>
    <string>{uuid_str}</string>

    <key>Version</key>
    <integer>1</integer>
</dict>
</plist>
"""

    profile_path = "certs/iSmartPro2027.mobileprovision"
    with open(profile_path, "w") as f:
        f.write(profile_content)

    if verbose:
        print(f"Provisioning profile created: {profile_path}")
