# Site Control iOS QA candidate

The existing index.html is bundled unchanged. This branch builds an unsigned iPhone/iPad simulator application only. No App Store upload, live deployment or changes to main are configured. The bundle identifier is provisional and must not be used for a signed release without verification.

Use Codemagic branch ios-build-qa and workflow Site Control iOS - Simulator QA. Existing regression tests run before XcodeGen and xcodebuild. After a successful build, verify UI, local data persistence, import/export, printing, localization and iPhone/iPad layouts. Native print is bridged for main-frame window.print; popups, blob downloads and Safari data migration have not been verified. TestFlight requires the confirmed production bundle identifier, signing credentials, app icon, and separate release configuration.
