# Purple Team Lab

Write-ups and scripts from my home lab, where I practice purple team work: attack a vulnerable host, find the evidence the attack leaves in the logs, fix the weakness, then check that the fix holds.

## Lab setup

- **Attacker:** Kali Linux (VirtualBox)
- **Target:** Metasploitable 2 (VirtualBox), on an isolated host-only network
- **Scanning:** Nessus Essentials, Nmap
- **Logs:** Linux auth.log on the target

Everything here runs inside my own isolated lab. None of it is aimed at systems I don't own.

## The loop

Every write-up follows the same four steps:

1. **Attack:** find and use the weakness
2. **Detect:** find the traces in the logs
3. **Fix:** close the weakness
4. **Verify:** attack again and confirm it's closed

## Write-ups

| Finding | Service | Status |
|---|---|---|
| Weak VNC authentication | VNC (5900) | Fix identified |
| Insecure rlogin service | rlogin (513) | Fix identified |
| vsftpd 2.3.4 backdoor | FTP (21) | Fixed |
| SMTP VRFY user enumeration | SMTP (25) | Fixed and verified |

## Scripts

Small Bash and Python tools I write along the way, like summarizing failed logins in auth.log.
