title: Vaultly Privacy Policy
app: Vaultly
---
<b>Effective Date:</b> May 8, 2026

<b>Last Updated:</b> May 8, 2026

Vaultly does not collect any personal data. Everything you enter — your subscription names, amounts, billing dates — is stored only on your iPhone and never sent anywhere. Vaultly has no servers, no accounts, no analytics, and no telemetry. The only network connection it makes is to Apple's in-app purchase servers, and only when you explicitly tap "Unlock Vaultly Pro" or "Restore purchase".

## 1. Who We Are

Vaultly is published by <b>Siempi AG</b>, a Swiss company. This policy describes how the Vaultly iOS app handles information when you use it.

Contact: info@siempi.ch

## 2. Summary of What We Collect

| <b>Category</b> | <b>We Collect?</b> |
| --- | --- |
| Personal information (name, email, phone, address) | ❌ No |
| Account credentials (no accounts exist) | ❌ No |
| Financial information (no payment details) | ❌ No — Apple processes purchases |
| Location data | ❌ No |
| Device identifiers (IDFA, IDFV, etc.) | ❌ No |
| Usage analytics | ❌ No |
| Crash reports / diagnostic data | ❌ No |
| Contacts, photos, microphone, camera | ❌ No |
| Browsing or search history | ❌ No |

<b>Vaultly is one of the rare apps that genuinely collects nothing.</b> This is by design: the app exists to give you a private way to track subscriptions without trusting any third party with that data.

## 3. Information You Enter into Vaultly

When you add a subscription in Vaultly, you provide the service name, amount, billing cycle, next renewal date, category, currency, and (optionally) a note. This information is:

- <b>Stored locally</b> on your iPhone using iOS encrypted local storage (AsyncStorage, which uses iOS file-system encryption tied to your device passcode / Face ID).
- <b>Never transmitted</b> to Siempi AG, Vaultly servers (we have none), or any third party.
- <b>Never read</b> by us. We cannot access it.
- <b>Permanently erased</b> when you uninstall Vaultly or use the app's "Erase all data" function in Settings → Danger Zone.

## 4. iCloud and Cloud Sync

<b>Vaultly does not use iCloud sync.</b> Subscription data does not back up to iCloud automatically. This is intentional: keeping data on a single device is the strongest privacy guarantee.

If iCloud sync is added in a future version (currently noted as "Coming Soon" on the paywall), it will be:

- Strictly opt-in (off by default)
- End-to-end encrypted using your iCloud Keychain
- Documented separately when the feature ships, with this policy updated

## 5. In-App Purchases

Vaultly offers a one-time, non-consumable in-app purchase called <b>Vaultly Pro</b> ($2.99 USD), which unlocks features such as unlimited subscriptions, custom billing cycles, multi-currency support, and spending insights.

When you tap "Unlock Vaultly Pro" or "Restore purchase":

- Vaultly communicates with <b>Apple's StoreKit servers</b> (apple.com).
- Apple processes the transaction. Apple — not Siempi AG — sees your Apple ID and payment details.
- Apple sends Vaultly only a binary signal: <i>purchased</i> or <i>not purchased</i>.
- Vaultly stores this single boolean (<code>isProUnlocked: true/false</code>) locally on your device. Vaultly does not store anything about your identity, payment method, or transaction history.

Apple's own privacy policy governs how Apple handles your transaction. See [Apple's Privacy Policy](https://www.apple.com/legal/privacy/).

## 6. Notifications

Vaultly schedules <b>local notifications</b> to remind you of upcoming subscription renewals. These notifications:

- Are scheduled <b>on your device</b>, by your device, using iOS's <code>UNUserNotificationCenter</code>.
- Are not delivered through Apple Push Notification Service (APNs).
- Do not require, request, or use any push notification token.
- Are not sent by Siempi AG — there is no Siempi AG server, and we have no way to send you a notification.

You may revoke notification permission at any time in iOS Settings → Notifications → Vaultly.

## 7. Biometric Authentication (Face ID / Touch ID)

If you enable biometric lock in Settings → Privacy:

- iOS prompts for Face ID or Touch ID before unlocking the app.
- The biometric data <b>never leaves your device</b> and is <b>never accessed by Vaultly</b>. iOS handles authentication entirely within its Secure Enclave.
- Vaultly only receives a yes/no result from iOS.

This is identical to how every other iOS app uses Face ID: the biometric data is owned and protected by Apple's hardware, not by Vaultly.

## 8. Third-Party Services

The only third-party services Vaultly's runtime touches are:

| <b>Service</b> | <b>Purpose</b> | <b>When</b> |
| --- | --- | --- |
| Apple StoreKit | Process Vaultly Pro purchase / restore | Only when you tap the corresponding button |
| iOS Notifications | Schedule local renewal reminders | When you save a subscription |
| iOS Local Authentication (Face ID / Touch ID) | Biometric app lock | When you enable the lock and unlock the app |

There are <b>no</b> analytics SDKs (no Firebase Analytics, no Mixpanel, no Segment, no Amplitude, etc.), <b>no</b> crash reporters (no Sentry, no Crashlytics), and <b>no</b> advertising frameworks.

## 9. Brand Logos

Vaultly displays brand glyphs (Netflix, Spotify, etc.) for visual recognition of your subscriptions. These glyphs are sourced from the open-source [Simple Icons](https://simpleicons.org/) library (CC0 license) and bundled into the app at build time. Displaying them does not contact any external service or send any data to those companies.

## 10. Children's Privacy

Vaultly is not directed at children under 13 (or under 16 in the EEA). We do not knowingly collect any information from children. The app is rated <b>4+</b> on the App Store, indicating it contains no objectionable content, but it is intended for a general audience managing their own subscriptions.

## 11. Data Security

Because Vaultly stores no data outside your device, the security of your subscription information is governed by:

1. <b>iOS file-system encryption.</b> All local app storage on iOS is encrypted at rest using AES-256, with the key derived from your device passcode. Without your passcode (or your face/fingerprint), your data cannot be read even if your device is lost or compromised.
2. <b>Optional biometric app lock.</b> When enabled, an additional Face ID / Touch ID prompt is required to open Vaultly, regardless of whether the device is unlocked.
3. <b>No external attack surface.</b> Because Vaultly does not have user accounts, servers, or remote APIs, there is no way for an attacker to access your data over the internet — there is nowhere to attack.

## 12. Your Rights

Even though we collect no personal data, you have the following controls:

- <b>Erase your data</b>: Settings → Danger Zone → <b>Erase all data</b>. Permanently deletes everything on this device.
- <b>Withdraw notification permission</b>: iOS Settings → Notifications → Vaultly.
- <b>Withdraw Face ID permission</b>: iOS Settings → Face ID & Passcode → Other Apps → Vaultly.
- <b>Uninstall</b>: deleting the app from your iPhone permanently erases all subscription data.

If you are a resident of the EU/EEA (GDPR) or California (CCPA/CPRA), you have additional rights — but because we collect, store, sell, or share <b>no</b> personal information, there is nothing to access, port, correct, or restrict. Contact us if you have questions about this.

## 13. Changes to This Policy

If we change this policy, we will:

- Update the "Last Updated" date at the top.
- Note material changes in the app's release notes.
- Continue to honor the privacy-first commitments above. We will not introduce data collection without an opt-in disclosure.

## 14. Contact

Questions, concerns, or rights requests:

<b>Siempi AG</b>

Email: info@siempi.ch

We respond to all privacy inquiries within 30 days.
