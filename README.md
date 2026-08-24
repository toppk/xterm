# xterm

This repository tracks upstream xterm as a reproducible Git history while
maintaining a structured source tree and a strict Meson build on `master`.
The current `master` branch is based on upstream **Patch #410**. That is a
recorded baseline, not a claim that this branch is always based on the newest
published patch.

## Build and run

From the repository root:

```sh
meson setup build
meson compile -C build
meson test -C build
./build/src/xterm
```

The default build enables strict compiler warnings and treats warnings as
errors. See [Building xterm](docs/BUILDING.md) for dependencies, build options,
and GCC and Clang configurations.

### Optional `luit` support

`luit` is an external character-set filter used to support legacy non-UTF-8
locales. Most modern Linux systems use UTF-8 and do not need it. Meson detects
either `luit` or the compatible `bluit` automatically.

A normal setup may therefore print `Program luit bluit found: NO` in red. This
does not indicate a failed build or a missing requirement. Meson stops with an
error when a dependency required by the selected configuration is missing.

To make the choice explicit, either disable the probe or require the program:

```sh
meson setup build -Dluit=disabled
meson setup build-luit -Dluit=enabled
```

The second command fails during setup if neither `luit` nor `bluit` is
installed.

### Build variants

Create independent build directories to test different compilers and feature
sets:

```sh
# GCC
CC=gcc meson setup build-gcc

# Clang
CC=clang meson setup build-clang

# GCC with every optional source feature enabled
CC=gcc meson setup build-gcc-all \
  -Dregis-graphics=true \
  -Dtrace=true \
  -Dbuiltin-xpms=true

# Support tools and tests without the xterm executable
meson setup build-minimal -Dxterm=disabled
```

Compile and test any variant by naming its build directory:

```sh
meson compile -C build-clang
meson test -C build-clang
```

Meson records compiler selection when a build directory is first created. To
change compilers, use a new build directory rather than reconfiguring an
existing one.

## Documentation

- [Intentional differences from upstream](DRIFT.md)
- [Upstream import and rebase workflow](UPSTREAM.md)
- [xterm user manual](docs/man/xterm.man)
- [Supported control sequences](docs/ctlseqs.txt)

## Historical README

The historical 1991 README follows, for posterity.

---

### Abandon All Hope, Ye Who Enter Here

This is undoubtedly the most ugly program in the distribution.  It was one of
the first "serious" programs ported, and still has a lot of historical baggage.
Ideally, there would be a general tty widget and then vt102 and tek4014
subwidgets so that they could be used in other programs.  We are trying to
clean things up as we go, but there is still a lot of work to do.

If you are porting this to a machine that has problems with overlapping
bcopy's, watch out!

There are two documents on xterm: the man page, xterm.man, which describes how
to use it, and ctlseqs.ms, which describes the control sequences it understands.
