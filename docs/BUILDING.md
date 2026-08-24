# Building xterm

xterm uses Meson and Ninja. A normal strict build is:

```sh
meson setup build
meson compile -C build
meson test -C build
```

The default build treats compiler warnings as errors. Pass `-Dwerror=false`
while investigating a new compiler warning, but keep the normal build clean.

The primary executable needs the development packages for X11, Xt, Xaw,
Xmu, Xext, and ncurses. Xft/fontconfig, Xinerama, Xcursor, Xpm, PCRE2, and
libutempter are detected as optional features. Meson reports the selected
feature set at the end of configuration.

The default behavior follows Fedora's long-standing xterm configuration:
Meta sends Escape, the backarrow key sends Delete, session logging is built
in, and Linux builds support the `spawn-new-terminal` action. These choices
can be changed with `-Dmeta-sends-escape`, `-Dbackarrow-key-is-bs`,
`-Dlogging`, and `-Dspawn-new-terminal`.

Meson obtains the Xt application-defaults installation directory from
`pkg-config`. Override it for a staged or nonstandard X installation with
`-Dapp-defaults-dir=/path/to/app-defaults`.

Useful development configurations include:

```sh
CC=gcc meson setup build-gcc
CC=clang meson setup build-clang
meson setup build-minimal -Dxterm=disabled
```

Use `meson configure build-gcc` to inspect or change feature options.
