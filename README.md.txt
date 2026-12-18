# websec-notes

Notes and tooling from hands-on web security practice (PortSwigger Web Security Academy), written up as I go.

## IDOR — Insecure Direct Object References (PortSwigger Lab)

**Lab:** https://portswigger.net/web-security/access-control/lab-insecure-direct-object-references
**Category:** Access Control / IDOR (OWASP API1 — Broken Object Level Authorization)

### The vulnerability

The lab exposes a live chat feature where support transcripts are downloadable via "/download-transcript/<id>.txt". 
The transcript ID is a plain sequential integer with no ownership check on the server side; any authenticated user can request any ID and read another user's transcript.

### Manual discovery

Using the lab's own chat, I captured the transcript-download request and confirmed the "<id>" parameter was the only thing distinguishing "my" transcript from anyone else's.
Changing it to an out-of-range value (e.g. "999") returned a distinct "400" response, giving a reliable baseline to tell a valid transcript apart from an invalid one.

### Automating it

"idor_enum.py" is a small Python script that walks a range of transcript IDs, using the authenticated session cookie, and reports which IDs return valid content versus the "400" baseline:

- Iterates IDs 0–24 against "/download-transcript/<id>.txt"
- Flags any response that deviates from the invalid-ID baseline (status + body length)
- Wraps each request in "try/except requests.RequestException" so one failed request doesn't kill the scan

Running it against the lab surfaced transcript "1", which contained a support chat log where the user was tricked into disclosing their account password in plain text.
A password that could then be used to authenticate as that user directly.

### The fix

The ID being hard-to-guess isn't a substitute for authorization. 
The server must verify that the requesting user owns the resource they're requesting — e.g. scoping the lookup to the authenticated user ("findByIdAndOwner(id, currentUser)"). 
Validating that the ID is well-formed is not enough.

### Files

- "idor_enum.py" — the enumeration script described above