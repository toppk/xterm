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

Useful development configurations include:

```sh
CC=gcc meson setup build-gcc
CC=clang meson setup build-clang
meson setup build-minimal -Dxterm=disabled
```

Use `meson configure build-gcc` to inspect or change feature options.
