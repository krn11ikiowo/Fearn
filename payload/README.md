This directory contains a minimal, placeholder iOS .app payload so the IPA packaging/signing step sees a valid Payload structure.

Files added:
- Info.plist: minimal bundle metadata
- Fearn: placeholder executable text file
- embedded.mobileprovision: placeholder provisioning file
- Resources/large_resource_1.dat, Resources/large_resource_2.dat: dummy resource files to increase packaging time

Notes:
- These are placeholders. If you need the build step to take at least 2 minutes, increase the size/number of files under payload/Payload/Fearn.app/Resources or add a pre-build sleep step in your workflow.
