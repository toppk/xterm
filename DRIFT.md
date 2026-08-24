# Drift from upstream xterm

<!-- markdownlint-disable MD013 -->

This file is the ledger of intentional differences between `master` and the
pristine `xterm-upstream` branch. It gives each noteworthy difference a stable
identifier so it can be discussed, proposed upstream, revised, or dropped
without having to rediscover its history.

The current `master` branch is based on upstream **Patch #410**, represented by
the tag `upstream/xterm-410`. This is an explicit baseline and may lag the
newest published xterm patch. It must be changed only when `master` is actually
rebased onto a newer imported patch level.

Purely mechanical consequences of an item, such as changed include paths after
a move, belong to that item and do not need separate entries.

## Active drift

| ID | Area | Summary | Upstream disposition |
|---|---|---|---|
| D001 | History | Reproducible patch-series Git importer | Local infrastructure |
| D002 | Layout | Organized source, data, documentation, test, and tool directories | Deliberate fork structure |
| D003 | Build | Meson is the only supported build system | Possible proposal after maturation |
| D004 | Quality | Strict C11 GCC and Clang warning policy | Possible proposal |
| D005 | Platform | Linux-first generated configuration, without setuid/setgid operation | Revisit as portability grows |
| D006 | Build/install | Generated files, tests, and complete install rules | Possible proposals in pieces |
| D007 | Resources | Fedora-derived modern runtime defaults | Policy; discuss individually |
| D008 | Features | Fedora-compatible keyboard, logging, and terminal-spawning defaults | Policy with Meson overrides |
| D009 | Desktop | Fedora desktop fixes plus current Desktop Entry and AppStream metadata | Good upstream candidate |
| D010 | Documentation | Current Linux Xorg configuration and font paths | Good upstream candidate |
| D011 | Installation | Discover the application-defaults directory from Xt | Good upstream candidate |

### D001: Reproducible upstream history

`tools/import-xterm-history` constructs `xterm-upstream` from the published
xterm-223 tarball and every subsequent patch. It creates one deterministic
commit and `upstream/xterm-NNN` tag per patch level, using the corresponding
ASCII-converted section of `xterm.log.html` as the commit message.

- Runtime impact: none.
- Rebase impact: this is the mechanism that advances the upstream side of a
  rebase.
- Rationale: upstream publishes a patch series rather than a Git repository.
- Operator safety: `tools/import-xterm-history --help` contains the incremental
  update, scratch reconstruction, cache recovery, and failure-resume runbook.
  The importer also refuses to move `xterm-upstream` while it is checked out.
- Detailed procedure: [UPSTREAM.md](UPSTREAM.md).

### D002: Organized repository layout

Upstream's release archive is intentionally flat. This branch moves files
without content changes into functional directories:

| Upstream content | Local location |
|---|---|
| C sources, headers, parser definitions | `src/` |
| Application defaults, launchers, icons, terminal data | `data/` |
| Manuals, change log, protocol and contributor documentation | `docs/` |
| VT, Tektronix, and unit tests | `tests/` |
| Code generators and maintenance commands | `tools/` |
| Distribution packaging examples | `package/` |

- Runtime impact: none by itself.
- Rebase impact: Git rename detection carries upstream edits across the move.
- Rationale: top-level source files are not acceptable for ongoing local
  development.
- Upstream disposition: expected to remain local.

### D003: Meson-only build

Meson and Ninja replace Imake, Autoconf, and the generated Makefile machinery.
The legacy build files and upstream `INSTALL` instructions are removed from
`master`; they remain intact on `xterm-upstream` and in every upstream tag.

- Runtime impact: configuration choices can affect compiled features; those
  choices are tracked separately below.
- Rebase impact: changes to upstream build scripts are normally resolved by
  updating Meson rather than restoring the old build.
- Rationale: one maintainable build definition for current development.

### D004: Strict compiler policy

The project builds as C11 with Meson's warning level 3 and treats warnings as
errors by default. Supported extra diagnostics include declaration-after-
statement, shadowing, strict prototypes, switch-enum coverage, and undefined
preprocessor identifiers. Both current GCC and Clang builds are kept clean.

- Runtime impact: none intended.
- Developer impact: a new compiler diagnostic breaks the default build until
  it is understood or fixed. `-Dwerror=false` is an investigation escape hatch.
- Rationale: warning debt should not accumulate during larger source surgery.

### D005: Linux-first generated configuration

The Meson configuration currently targets modern Linux first rather than
replicating every historical Autoconf probe and vendor-Unix branch.

- Privileged setuid and setgid operation is disabled. Login records use
  `libutempter` when available.
- Linux utmp/lastlog structure details are selected explicitly.
- System V `sys/ptem.h` and the obsolete Linux `XKBbells.h` convenience header
  are not probed on Linux.
- Terminfo is the terminal database interface.
- Optional Xft, Xinerama, Xcursor, Xpm, DBE, PCRE2, `libutempter`, and `luit`
  support is detected through Meson options.

This is an acknowledged portability boundary, not a claim that upstream's
other supported systems are unimportant. Add a platform only with a tested
configuration and update this entry.

### D006: Generation, tests, and installation

Python generators replace build-time shell transformations for parser tables,
built-in icons, class-specific application defaults, and manual pages. Meson
also adds unit tests for wcwidth behavior, character classes, and PTY data
paths.

The install rules deliberately include items easy to miss when looking only at
the build tree:

- `xterm`, `resize`, `uxterm`, and `koi8rxterm`, with their manual pages;
- all six application-defaults files, including generated `UXTerm-color` and
  `KOI8RXTerm-color`;
- Desktop Entry, AppStream, themed PNG/SVG, and legacy XPM assets;
- `README.i18n`, `THANKS`, `ctlseqs.txt`, and `xterm.log.html`;
- raw termcap/terminfo sources and compiled terminfo entries when `tic` exists.

The 48-by-48 mini icon installs under the theme name `mini.xterm.png`, while
its size-bearing source filename remains unchanged.

### D007: Fedora-derived application defaults

The following resources are active in `data/app-defaults/XTerm.ad`, based on
Fedora's downstream defaults:

| Resource | Local default | Compatibility consequence |
|---|---|---|
| `allowFontOps` | `false` | Host output cannot change fonts without user opt-in |
| `allowTcapOps` | `false` | Host output cannot query termcap data without user opt-in |
| `eightBitInput` | `false` | Matches modern UTF-8 input expectations |
| `scrollBar` | `true` | Changes the initial visible interface |
| `utf8Title` | `true` | Treats window titles as UTF-8 |
| `termName` | `xterm-256color` | Remote hosts need the matching terminfo entry |

- Origin: Fedora rawhide
  [`xterm-defaults.patch`](https://src.fedoraproject.org/rpms/xterm/blob/rawhide/f/xterm-defaults.patch),
  reviewed at xterm 410 on 2026-08-23.
- Local-system interaction: a binary using the `XTerm` application class also
  reads an already-installed system `XTerm` resource file. Carrying these
  defaults matters when this project's resource files are installed or used
  explicitly.
- Discussion note: the scrollbar preference is UI policy; the other settings
  are primarily security or modern encoding/capability defaults.

### D008: Fedora-compatible compiled behavior

The default Meson profile incorporates relevant Fedora configure choices:

| Behavior | Default | Meson option |
|---|---|---|
| Meta prefixes input with Escape | enabled | `meta-sends-escape` |
| Backarrow sends Backspace | disabled (it sends Delete) | `backarrow-key-is-bs` |
| `spawn-new-terminal` action | automatic on Linux procfs | `spawn-new-terminal` |
| Session logging to ordinary files | enabled | `logging` |

Logging does not enable execution of a logfile filter. Linux terminal-group
handling uses xterm's `tty` fallback; readline mouse support, PCRE2, and
`libutempter` were already enabled by the Meson profile.

These defaults change user-visible behavior but not escape-sequence protocol
compatibility. Each is exposed as an option so another distribution can select
policy without patching source.

### D009: Desktop and AppStream metadata

The Fedora desktop patch is carried for both `xterm.desktop` and
`uxterm.desktop`: each has `GenericName=Terminal` and uses the themed
`xterm-color` icon name. The obsolete Desktop Entry `Encoding` key is removed.

The AppStream component is modernized to:

- use the `desktop-application` component type;
- use the reverse-domain ID `net.invisible_island.xterm`;
- declare the `xterm.desktop` launchable and structured developer identity;
- omit empty donation and translation URLs.

The metadata installs in `share/metainfo`, rather than Fedora's legacy
`share/appdata` location.

### D010: Current Linux paths in the manual

The bitmap-font discussion names `/etc/X11/xorg.conf` and
`/usr/share/X11/fonts/misc`, replacing obsolete XFree86 and
`/usr/lib/X11/fonts` examples. This carries the useful result of Fedora's
`xterm-man-paths.patch` without its Autoconf-specific token machinery.

### D011: Xt application-defaults discovery

When `app-defaults-dir` is empty, Meson obtains `appdefaultdir` from the Xt
`pkg-config` metadata. This resolves to `/usr/share/X11/app-defaults` on Fedora
instead of using a hard-coded `/etc/X11/app-defaults` path. A packager can set
`-Dapp-defaults-dir=/path` explicitly.

## Reviewed Fedora differences not carried

The Fedora rawhide
[`xterm.spec`](https://src.fedoraproject.org/rpms/xterm/blob/rawhide/f/xterm.spec)
was reviewed at commit `0be3e62` on 2026-08-23. These differences were
considered and intentionally excluded:

| Item | Decision |
|---|---|
| `xterm-configure-c99.patch` | Not applied by Fedora at xterm 410; the fix is already upstream and the patched build system is absent here |
| External `16colors.txt` | Fedora packaging artifact; the upstream interactive test remains at `tests/vttests/16colors.sh` |
| RPM build IDs, compression, ownership, and `resize` subpackage split | Package-manager responsibilities, not source-tree changes |
| Installation in `share/appdata` | Retain the current AppStream `share/metainfo` location |

## Compatibility boundary

No terminal emulation or control-sequence implementation has been deliberately
changed yet. Current runtime drift comes from compiled feature selection and Xt
resource defaults. In particular, `TERM=xterm-256color` assumes the remote
machine has that terminfo entry; this should be reconsidered if compatibility
with minimal or old remote systems becomes a priority.

## Maintenance rule

Every change that adds, materially changes, or removes an upstream difference
must update this ledger in the same commit. When importing a new upstream patch:

1. advance `xterm-upstream` and rebase `master` as described in `UPSTREAM.md`;
2. update the Patch-number baseline at the top of this file and in `README.md`;
3. check each active drift item for an upstream equivalent or conflict;
4. remove items that upstream absorbed, recording that fact in the commit;
5. review current downstream packages when their policy is relevant;
6. run GCC and Clang builds, tests, metadata validation, and a staged install.

Useful review commands are:

```sh
git log --oneline xterm-upstream..master
git diff --find-renames xterm-upstream..master
```
