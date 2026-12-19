# Profile privacy checklist

These are manual GitHub UI/account steps. Publishing cannot silently change your account privacy or erase existing history.

## Before publishing

- [ ] Settings → Emails: enable **Keep my email addresses private**.
- [ ] Enable **Block command line pushes that expose my email**. Check that GitHub's noreply address is exactly `208268849+SyntaxSouq@users.noreply.github.com`.
- [ ] Public profile: leave **Display current local time** off. Review location, employer, website and social links for unnecessary disclosure.
- [ ] Profile settings: review **Private contributions** and achievement visibility. Decide how much activity information you want public.
- [ ] Settings → Password and authentication: enable 2FA and preferably a passkey/security key; keep recovery codes offline.
- [ ] Create a short-lived fine-grained GitHub token restricted to your portfolio repositories. The publisher needs Contents and Administration read/write; Metadata is read-only by GitHub design. Repository creation/rename needs appropriate account permissions. A bio update additionally needs user Profile write permission; it is optional.
- [ ] Create a PyPI token with the narrowest scope available (an account token may be required to create new projects). Never paste tokens into chat, source files, command arguments or screenshots. The publisher prompts silently.

## Commit identity going forward

- [ ] Review the exact noreply address in GitHub Settings → Emails. For each repo you use, manually run if desired:

  ```sh
  git config --local user.name SyntaxSouq
  git config --local user.email 208268849+SyntaxSouq@users.noreply.github.com
  ```

  The implementation/publisher does not run these commands or change your Git configuration. Local portfolio commits used `GIT_AUTHOR_*`, `GIT_COMMITTER_*` and `TZ=UTC` per command.
- [ ] Use UTC for both new author and committer dates. `git commit --date` changes only the author date; review both with `git log --format=fuller`.
- [ ] Run `commitprint scan . --fail-on high` before publishing. Its GitHub Action can automate authorized team checks; logs themselves contain metadata evidence.
- [ ] Remember: a noreply email does not conceal your account, commit times, signatures, names or activity. UTC is an offset convention, not a guarantee.

## What cannot be fixed prospectively

- [ ] ShadowShift's old personal Gmail address remains visible in its existing Git history, fork and caches. Future-only hygiene does not remove it.
- [ ] Old TraceZero commits retain their original timestamps/offsets. Consolidation preserves their identities and history.
- [ ] Do not force-push or rewrite shared history casually. `.mailmap` changes presentation only; it does not remove stored identities.

## After publishing

- [ ] Manually pin these five repositories: `ShadowShift`, `gnome-extensions`, `tracezero`, `commitprint`, `unvoice`. GitHub's API does not support profile pins.
- [ ] Confirm the `SyntaxSouq/SyntaxSouq` repository is public and its profile README is visible.
- [ ] Verify the legacy `tracezero-v0.1.1` repo has a moved notice and is archived. Archiving is reversible.
- [ ] Verify all releases and PyPI distributions. GitHub Actions may still be blocked by the pre-existing billing lock; resolve billing separately before trusting CI badges.
- [ ] Revoke the GitHub and PyPI publishing tokens immediately after verification.
- [ ] Inspect public profile, release assets and workflow logs for unintended personal data. Report issues with synthetic evidence only.

The other inactive repositories are excluded from this portfolio stack and left untouched.
