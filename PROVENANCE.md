# Source and verification

Official repository · [awesome-chanlun](https://github.com/ChanProof/awesome-chanlun)

This index is dedicated to the public domain under CC0 1.0. Credit and links are optional. Linked projects retain their own licenses.

## Check a copy

1. Compare its history with the [official commits](https://github.com/ChanProof/awesome-chanlun/commits/main). Check the Verified badge and signer on GitHub.
2. The [baseline](provenance/baseline.json) records the parent commit, Git tree, license SHA-256 and any earlier GitHub release assets. In a trusted checkout run `git rev-parse HEAD^{tree}` at the recorded revision. Compare downloaded assets with `sha256sum FILE`.
3. For immutable releases use `gh release verify TAG --repo ChanProof/awesome-chanlun` and `gh release verify-asset TAG FILE --repo ChanProof/awesome-chanlun`. Earlier releases remain historical snapshots.

## Maintainers

Use signed commits. Create a draft release, attach the final files and checksums, verify the target revision, then publish. GitHub locks the published tag and assets and generates a release attestation. Keep a separate copy of the release evidence.
