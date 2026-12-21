<p align="center"><img src="assets/banner.png" alt="SyntaxSouq: Rotate → Automate → Verify → Prevent" width="100%"></p>

<p align="center"><strong>Defensive privacy &amp; security tooling: audit your own footprint.</strong></p>
<p align="center">
<img alt="Self-audit scope" src="https://img.shields.io/badge/scope-self--audit-a78bfa">
<img alt="Open source" src="https://img.shields.io/badge/open-source-22d3ee">
<img alt="No tracking widgets" src="https://img.shields.io/badge/profile-no%20tracking%20widgets-334155">
<a href="https://SyntaxSouq.github.io"><img alt="Live portfolio site" src="https://img.shields.io/badge/%F0%9F%8C%90%20live-syntaxsouq.github.io-4f46e5"></a>
</p>

<p align="center">🌐 Portfolio &amp; projects: <a href="https://SyntaxSouq.github.io">https://SyntaxSouq.github.io</a></p>

I build small, inspectable tools to test privacy assumptions on systems, repositories and writing I own. Rotation alone isn't unlinkability; a score isn't a guarantee. Measure, understand the limits, and improve the configuration.

## The stack

```text
ROTATE                AUTOMATE                      VERIFY                 PREVENT
ShadowShift     →     GNOME extensions        →     TraceZero        →     ClipSentry [roadmap]
                      CommitPrint Action             CommitPrint           TunnelGuard [roadmap]
                                                     Unvoice
```

| Project | Role | Install / start | Status |
|---|---|---|---|
| [ShadowShift](https://github.com/SyntaxSouq/ShadowShift) | Tor circuit rotation on Linux | `pipx install shadowshift` | v2.0.1 |
| [GNOME extensions](https://github.com/SyntaxSouq/Gnome-Extensions) | Desktop scans and Tor control | Clone, then `gnome-extensions pack` | v0.1.0; local installation |
| [TraceZero](https://github.com/SyntaxSouq/TraceZero) | Network leaks, fingerprints and cross-session linkability | `pipx install tracezero-cli` | v0.1.3; consolidated repo |
| [CommitPrint](https://github.com/SyntaxSouq/CommitPrint) | Git identity, timezone and activity self-audit; CI Action | Clone, then `pipx install .` | v0.1.0 MVP |
| [Unvoice](https://github.com/SyntaxSouq/Unvoice) | English writing-style linkability; optional local Ollama rewriting | Clone, then `pipx install .` | v0.1.0 MVP; uncalibrated |

The same CLI packages also support `uv tool install`. New releases are prepared locally until the portfolio publisher is run; repository READMEs include step-by-step source installs. On PyPI only `shadowshift` and `tracezero-cli` are published — note TraceZero installs as **`tracezero-cli`** (the plain `tracezero` name is an unrelated project), and Ramform, CommitPrint, Unvoice, Caelyx and Acta install from their repositories. TraceZero's v0.1.1 and v0.1.2 histories remain available as tags in the canonical repository.

## Defensive-scope principles

- Audit your own systems, repos and texts, or obtain explicit permission.
- No anonymity claims. Fingerprints, content and metadata may still identify you.
- Prefer local processing; make outbound requests and data flows explicit.
- Keep fixtures and demos synthetic. Never submit private writing, tokens or real personal metadata in issues.
- Future-only identity hygiene; do not quietly rewrite shared history.

## Now building

- **CommitPrint:** tested read-only metadata audit, severity thresholds and a composite GitHub Action. Broader, budgeted API coverage is next.
- **Unvoice:** deterministic impostors-style scoring and local rewriting. Modern-domain validation and meaning-preservation evaluation remain open work.
- **ClipSentry / TunnelGuard:** roadmap concepts only; not released products.

Contributions are welcome, especially reproducible tests, honest limitations and defensive-use documentation. See each repository's contributing section.

## Profile privacy

No visitor counters or third-party statistics widgets. The banner is a locally rendered PNG (editable source in `assets/banner.svg`, regenerate with `scripts/make_assets.py`); badges are static shields.io images. Account settings, repository pins and token revocation are manual: [PROFILE_PRIVACY.md](PROFILE_PRIVACY.md).
