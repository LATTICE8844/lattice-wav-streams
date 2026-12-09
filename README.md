# Native original WAV audio — The Threshing Floor

This free GitHub Pages asset project provides ordinary, seekable WAV URLs for
the existing music player. The browser can buffer only what it needs instead of
waiting for a complete file to be downloaded into a private disk cache.

The source is the already verified, immutable binary-piece project at
https://lattice8844.github.io/lattice-original-audio/v1/ . The workflow assembles
those pieces without any sample conversion and verifies every source piece and
complete WAV against the approved SHA-256 manifest before publishing. The seven
original files total 888,114,872 bytes, below the 1 GB Pages site limit. Large
WAVs are published in the Pages artifact, not committed as oversized Git blobs.

The website, the original chunk project, originals, and old MP3/M4A fallback files
are retained. This repository does not implement a player or change the site's
deployment configuration, presentation code, design, audio decoder or waveform.

Public checksums: `integrity.json`. Audio: `v1/NAME.wav`.

This deployment group contains OUT_THE_BASEMENT, DRAG_ME and WOUNDED_HEALER
(424,730,448 bytes). The other four originals are published independently in
`LATTICE8844/lattice-wav-streams-b`. Smaller publication artifacts stay within
the Pages deployment time limit; the original samples and full WAV files are
unchanged. When the repository selection variable changes, commit its new
selection here as well: Pages deployment identities include the source commit,
so reusing a source SHA for different artifacts is not a fresh publication.

References:
- https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages
- https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits
