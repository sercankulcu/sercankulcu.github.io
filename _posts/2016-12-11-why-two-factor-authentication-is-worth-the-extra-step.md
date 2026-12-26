---
title: 'Why Two Factor Authentication Is Worth The Extra Step'
excerpt: "Why two-factor authentication matters after huge password breaches: how TOTP codes work, SMS and SIM swapping, hardware tokens, and saving backup codes."
date: 2016-12-11
permalink: /posts/2016/12/why-two-factor-authentication-is-worth-the-extra-step/
tags:
  - security
  - web
---

A password on its own is a weak lock, and 2016 has shown this again and again. In May, it turned out that LinkedIn's 2012 breach, first reported as 6.5 million password hashes, actually covered about 117 million accounts, stored as unsalted SHA-1 hashes that are easy to crack. In August, Dropbox confirmed that 68 million account credentials from 2012 were circulating. In September, Yahoo disclosed that data for 500 million accounts had been stolen in 2014. Adobe and many other services have had large breaches too. The stolen credentials from these breaches are traded and combined into large credential lists that attackers use in automated "credential stuffing" attacks — testing username and password combinations across many services simultaneously.

If you use the same password on multiple services, a breach at any one of them threatens the others. Most people reuse passwords, because remembering distinct strong passwords for dozens of accounts is genuinely difficult. A [password generator](/apps/password-generator/) can create a different strong password for each account.

Two-factor authentication (2FA) changes the threat model. Even if an attacker has your username and password, they also need the second factor — and that factor is typically device-bound.

## How TOTP authenticators work

The most common form of second factor is a time-based one-time password (TOTP), standardized in RFC 6238. Apps like Google Authenticator, Authy, and Microsoft Authenticator implement this standard.

During setup, usually by scanning a QR code, the server and your authenticator app share a secret key. Both sides divide the current Unix time by 30 to get a counter, compute HMAC-SHA1 of that counter with the shared secret, and reduce the result to a six-digit number. The numbers match because both sides run the same computation on the same inputs, and no network connection is needed on the phone. Every 30 seconds the counter changes and so does the code.

An attacker who steals your password but does not have your phone cannot generate valid codes. TOTP is not perfect, though. A convincing phishing page can ask for the code as well as the password and use both immediately, within the 30-second window. A well-built server also refuses a code that has already been used once.

## SMS codes and their weakness

SMS authentication, receiving a code by text message, gives real protection against bulk credential stuffing, because an attacker with a list of a million passwords cannot also intercept a million phones. Against a targeted attack it is weaker. In July, the US standards body NIST published a draft of its new digital identity guidelines (SP 800-63B) that proposed deprecating SMS as an out-of-band authenticator, partly because messages can be intercepted or redirected.

SIM swapping is the primary mechanism: an attacker contacts a mobile carrier, impersonates the account holder using personal information gathered from social engineering or public sources, and asks for the phone number to be transferred to a new SIM the attacker controls. The attacker then receives the victim's text messages. This is not theoretical: in June 2016, the Twitter account of activist DeRay Mckesson was taken over after someone persuaded his carrier to move his number to a new SIM, even though he had two-factor authentication turned on.

For most accounts and most users, SMS 2FA is substantially better than no 2FA. For accounts where targeted attacks are plausible — senior employees, people with high-value accounts — TOTP or hardware tokens are worth the additional setup.

## Hardware tokens

YubiKey and similar hardware tokens implement FIDO U2F (Universal 2nd Factor), an open standard from the FIDO Alliance. The token plugs into a USB port (some models also work over NFC) and signs a challenge from the server using a private key stored on the device. The private key never leaves the hardware. Phishing is defeated because the browser passes the real domain of the page to the token and the signature is bound to it — a phishing site with a different domain cannot obtain a valid signature even if the user types their password there.

Google has supported U2F security keys since 2014 and GitHub since 2015, but for now Chrome and, since September, Opera are the only well-known browsers with built-in support, and a key costs money. That is why they are still mainly used by technical users and companies.

## Recovery matters as much as setup

2FA introduces a new problem: if the second factor is lost, the account may be inaccessible. Every service that offers 2FA should also offer backup codes — typically a set of ten or twenty single-use codes that bypass the normal second factor — which should be stored securely offline. Setting up 2FA without saving backup codes is a mistake that can result in permanent lockout.

The security improvement from 2FA is real and significant. A stolen password without the second factor is nearly worthless to an attacker. For email, cloud storage, and financial accounts especially, the extra step is proportional to what is being protected.

If I had to choose one account to protect first, it would be email. Almost every other service sends its password reset link there, so whoever controls the inbox can take over the rest. Ten minutes spent turning on 2FA for that one account, and printing its backup codes, is the best security investment most people can make this year.

## Afterwards

In 2018, Google said it had had no reported or confirmed account takeovers since it began requiring security keys for its more than 85,000 employees in early 2017.

**Sources:** [RFC 6238: TOTP (IETF)](https://datatracker.ietf.org/doc/html/rfc6238), [NIST SP 800-63 Digital Identity Guidelines](https://pages.nist.gov/800-63-3/), [Over a dozen services supporting FIDO U2F (Yubico)](https://yubico.com/blog/over-a-dozen-services-supporting-fido-u2f), [Google: Security Keys Neutralized Employee Phishing (Krebs on Security)](https://krebsonsecurity.com/2018/07/google-security-keys-neutralized-employee-phishing/)
