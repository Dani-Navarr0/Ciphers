# RFC 3161 timestamps of the solutions

Proof that the solutions in this repository existed, with exactly this content, no later than the time signed by independent Time-Stamping Authorities (TSAs), per [RFC 3161](https://www.rfc-editor.org/rfc/rfc3161).

An RFC 3161 token certifies the time **at which the TSA received the hash** (RFC 3161 §2.4.2, `genTime`); it cannot be backdated. So:

- **Solutions found before 16/12/2026** are covered by one manifest stamped on 16/12/2026 ([2026-12-16/](2026-12-16/)). The manifest also records, for each solution, the date written in the file, the git commit that added it, and the time GitHub's server recorded the first push holding it. Git commit dates are set by the committer; the GitHub push times are GitHub's own records.
- **New solutions** in `Solved/Le Figaro/to be reported/` get their own token at commit time, `<file>.md.tsr` beside the file (see [the hook](#new-solutions-pre-commit-hook)).

## 2026-12-16 bundle

| File | What it is |
|---|---|
| `manifest.tsv` | One row per file: SHA-256 of the file as committed at HEAD `96bc407`, solver, found date written in the file, first commit with the solution (dates, path, SHA-256 of the file in that commit), and the earliest GitHub push holding it (server time, push head, path, SHA-256 of the file in that push). |
| `manifest.tsq` | The RFC 3161 request (SHA-256 of `manifest.tsv`). |
| `manifest.digicert.tsr`, `manifest.sectigo.tsr`, `manifest.freetsa.tsr` | Tokens from three independent TSAs over the same hash. |
| `github-activity.json` | GitHub's push records for the repository (`GET /repos/Dani-Navarr0/Ciphers/activity`), as fetched on 16/12/2026, the source of the push times. |

Hashes are of the bytes stored in git (LF line endings), which is what GitHub serves raw. A Windows checkout with `core.autocrlf=true` has CRLF files with different hashes: hash `git show HEAD:<path>`, not the checked-out file.

### Verify

```sh
cd timestamps/2026-12-16
for t in digicert sectigo freetsa; do
  openssl ts -verify -in manifest.$t.tsr -data manifest.tsv -CAfile ../certs/tsa-roots.pem
done
openssl ts -reply -in manifest.digicert.tsr -text      # shows the signed time and hash
```

Then check a solution against its row:

```sh
git show "HEAD:Solved/Le Figaro/<family>/<file>.md" | sha256sum
```

and, for the found-date evidence, `git show <first_commit>:"<path_at_that_commit>" | sha256sum` against `sha256_at_that_commit`.

### History rewrite note

A force push on 2026-12-10T15:36:04Z rewrote the history. The 132 pushes before it point to commits that are not on `main` any more. On 16/12/2026 GitHub still served all of them by SHA (`git fetch origin <sha>`), and the push times in the manifest use them; the file hashes recorded for those pushes (`sha256_in_push`) keep the evidence checkable even if GitHub later drops those commits.

## New solutions: pre-commit hook

[`.githooks/pre-commit`](../.githooks/pre-commit) runs on every commit. For each new, changed, renamed or copied `.md` solution in `Solved/Le Figaro/to be reported/` (README.md excluded) it:

1. hashes the staged file (SHA-256, exact committed bytes);
2. keeps an existing staged `<file>.md.tsr` if it already verifies against that content;
3. otherwise asks DigiCert, then Sectigo, then FreeTSA for a token, verifies it against [`certs/tsa-roots.pem`](certs/tsa-roots.pem) (signature, hash and request nonce), writes `<file>.md.tsr` and stages it in the same commit;
4. stops the commit if no TSA gives a valid token (for example offline).

Enable it once per clone:

```sh
git config core.hooksPath .githooks
```

When a solution moves from `to be reported` to its family folder, `git mv` its `.md.tsr` with it. A token covers exact bytes: an edit after stamping needs a new token (the hook does this inside `to be reported`; earlier tokens stay in git history). `git commit --no-verify` skips the hook.

Moving a solution removes its *To be reported* banner, so a moved token no longer matches the current file. It still verifies against the version that was stamped, which stays in git history:

| Moved solution (22/12/2026) | Stamped version: commit | Folder in that commit, under `Solved/Le Figaro/to be reported/` |
|---|---|---|
| 18800807-7, 18810924-7 | `4a7334e` | `1880-1881 simple keys/` |
| 18940706-NE, 18950803-NE | `f08d170` | `1894-1895 NE family/` |

For these, use `git show "<commit>:Solved/Le Figaro/to be reported/<family>/<file>.md" > f.md` in the check below, with the `.tsr` from its new folder.

Verify one:

```sh
git show "HEAD:Solved/Le Figaro/to be reported/<family>/<file>.md" > f.md
openssl ts -verify -in "Solved/Le Figaro/to be reported/<family>/<file>.md.tsr" -data f.md -CAfile timestamps/certs/tsa-roots.pem
```

## Root certificates (`certs/`)

| File | Certificate | SHA-256 fingerprint |
|---|---|---|
| `digicert-roots.pem` | DigiCert Assured ID Root CA | `3E:90:99:B5:01:5E:8F:48:6C:00:BC:EA:9D:11:1E:E7:21:FA:BA:35:5A:89:BC:F1:DF:69:56:1E:3D:C6:32:5C` |
| `digicert-roots.pem` | DigiCert Trusted Root G4 | `55:2F:7B:DC:F1:A7:AF:9E:6C:E6:72:01:7F:4F:12:AB:F7:72:40:C7:8E:76:1A:C2:03:D1:D9:D2:0A:C8:99:88` |
| `sectigo-roots.pem` | USERTrust RSA Certification Authority | `E7:93:C9:B0:2F:D8:AA:13:E2:1C:31:22:8A:CC:B0:81:19:64:3B:74:9C:89:89:64:B1:74:6D:46:C3:D4:CB:D2` |
| `freetsa-cacert.pem` | Free TSA Root CA (CN www.freetsa.org) | `A6:37:9E:7C:EC:C0:5F:AA:3C:BF:07:60:13:D7:45:E3:27:BB:BA:A3:8C:0B:9A:F2:24:69:D4:70:1D:18:AA:BC` |
| `freetsa-tsa.crt` | Free TSA signing certificate (not a root) | `32:E8:41:A9:5C:C1:16:41:01:FF:DE:41:29:8E:F2:FC:75:C1:C4:37:2E:F0:95:E8:8A:6B:BD:47:DF:B1:91:FC` |
| `tsa-roots.pem` | The four roots above in one file | |

The DigiCert and Sectigo roots come from the Git for Windows CA bundle; the FreeTSA files from https://freetsa.org/files/. Check the fingerprints against the issuers before relying on them.
