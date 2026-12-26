---
title: LastPass Discloses Password Vault Breach Details
excerpt: "LastPass's December 2022 disclosure: how the August incident led to stolen vault backups, which data was encrypted, and why master password strength mattered."
date: 2022-12-22
permalink: /posts/2022/12/lastpass-discloses-password-vault-breach-details/
tags:
  - technology
  - computing-history
  - history
---

Today LastPass published the details of its latest security incident, and they are much worse than its earlier notices suggested. An attacker has copied a backup of customer vault data from LastPass's cloud storage.

## How it happened

The story has three steps. On August 25, LastPass said that someone had broken into its development environment through a compromised developer account and taken source code and technical information. At that time the company said customer data and vaults were not affected. On November 30, it said that an unauthorised party had used information from the August incident to get into a third-party cloud storage service that LastPass shares with its parent company, GoTo, and that some customer information had been accessed.

Today's update explains the link. The source code and technical information taken in August were used to target another employee, and that gave the attacker credentials and keys to the cloud storage environment. From there the attacker copied two things: a backup of basic customer account data, and a backup of customer vaults taken from an encrypted storage container.

## What was encrypted and what was not

The account data is in plain text: company names, user names, billing addresses, email addresses, phone numbers and the IP addresses customers used to reach the service.

The vaults are mixed. Website usernames and passwords, secure notes and form-fill data are encrypted with 256-bit AES, using a key derived from the user's master password. LastPass never knows the master password, so it cannot decrypt these fields itself. But the website URLs in each vault are not encrypted.

This detail matters more than it seems. Anyone holding the backup can see which sites each customer has accounts with, together with that customer's email address. An attacker can therefore pick the most valuable targets first, such as people with accounts at cryptocurrency exchanges, banks or corporate VPNs, and spend computing time only on their vaults. The same data is also ideal for phishing emails that look like they come from LastPass or from one of those sites.

## Offline cracking

The real danger is that the attacker has a copy of the encrypted data. There is no login page, no rate limit and no account lockout. They can try passwords as fast as their hardware allows, for as long as they like.

LastPass makes each guess expensive with PBKDF2-SHA256, which repeats the hash many times before producing the key. The notice says the default is 100,100 iterations, and that since 2018 master passwords must be at least twelve characters. Under those settings, LastPass says, guessing a strong, unique master password would take millions of years with current technology. That is true for a long random password. It is not true for a short or reused one, or for an account that does not use those defaults. The notice admits that such vaults would take far fewer attempts to crack, but not how many of them there are.

## What I would do now

If you use LastPass, I think the safe assumption is that your vault will eventually be attacked offline:

- If your master password was short, reused elsewhere, or based on words, change the passwords stored in the vault, starting with email, banking and work accounts. Changing the master password now does not protect the copy that was stolen.
- Check the PBKDF2 iteration setting in your account and raise it if it is lower than the current default.
- Turn on two-factor authentication on the important accounts themselves, so a stolen password alone is not enough.
- Never keep cryptocurrency wallet seed phrases in a cloud password manager. A seed phrase cannot be changed after a leak; the money can only be moved.
- Be suspicious of any email about this breach that asks you to click a link.

My view: the encryption design did roughly what it was supposed to do. What failed was the company's handling of the incident. For four months its notices played down the damage, and even today the unencrypted URLs appear in the text as a small detail. A password manager asks for a great deal of trust, and clear communication is part of what it owes in return.

## Afterwards

In the following days, security researchers such as Wladimir Palant and Jeremi Gosney showed that many older accounts had never been moved to the 100,100 default: some used 5,000 iterations, and some as few as 1 or 500, which made their vaults far easier to crack. They also found that older vault entries had been encrypted in the weaker ECB mode. In early 2023 LastPass explained that the attacker had reached a DevOps engineer's home computer through a vulnerable third-party media software package, stolen credentials from it, and accessed the cloud storage between August and October 2022. OWASP now recommends 600,000 iterations of PBKDF2-HMAC-SHA256 for password storage. During 2023, researchers documented a pattern of cryptocurrency thefts from people who had stored seed phrases in LastPass. By September 2023, MetaMask developer Taylor Monahan and researcher Nick Bax had linked more than $35 million in stolen cryptocurrency to cracked LastPass vaults, though they could not prove the link conclusively.

**Sources:** [Notice of Recent Security Incident (LastPass)](https://blog.lastpass.com/posts/2022/12/notice-of-recent-security-incident), [Experts Fear Crooks are Cracking Keys Stolen in LastPass Breach (Krebs on Security)](https://krebsonsecurity.com/2023/09/experts-fear-crooks-are-cracking-keys-stolen-in-lastpass-breach/), [Password Storage Cheat Sheet (OWASP)](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html)
