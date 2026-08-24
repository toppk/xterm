parser_generator = files('../tools/generate/parse-table.py')
icon_generator = files('../tools/generate/builtin-icons.py')

vtparse_hin = custom_target(
    'VTparse.hin',
    input: 'VTparse.def',
    output: 'VTparse.hin',
    command: [python, parser_generator, 'header', '@INPUT@', '@OUTPUT@'],
)
vtparse_cin = custom_target(
    'VTparse.cin',
    input: 'VTparse.def',
    output: 'VTparse.cin',
    command: [python, parser_generator, 'table', '@INPUT@', '@OUTPUT@'],
)
tekparse_hin = custom_target(
    'Tekparse.hin',
    input: 'Tekparse.def',
    output: 'Tekparse.hin',
    command: [python, parser_generator, 'header', '@INPUT@', '@OUTPUT@'],
)
tekparse_cin = custom_target(
    'Tekparse.cin',
    input: 'Tekparse.def',
    output: 'Tekparse.cin',
    command: [python, parser_generator, 'table', '@INPUT@', '@OUTPUT@'],
)
builtin_icons_h = custom_target(
    'builtin_icons.h',
    input: [
        '../data/icons/mini.xterm_48x48.xpm',
        '../data/icons/mini.xterm.xpms',
        '../data/icons/filled-xterm.xpms',
        '../data/icons/xterm.xpms',
        '../data/icons/xterm-color.xpms',
    ],
    output: 'builtin_icons.h',
    command: [
        python,
        icon_generator,
        meson.project_source_root() / 'data/icons',
        '@OUTPUT@',
    ],
)

common_c_args = [
    '-DHAVE_CONFIG_H',
    '-DDEFCLASS="XTerm"',
    '-DPIXMAP_ROOTDIR="' + get_option('prefix') / get_option('datadir') / 'pixmaps' + '"',
]

if build_xterm
    xterm_sources = files(
        'button.c',
        'cachedGCs.c',
        'charproc.c',
        'charsets.c',
        'cursor.c',
        'data.c',
        'doublechr.c',
        'fontutils.c',
        'input.c',
        'keysym2ucs.c',
        'linedata.c',
        'main.c',
        'menu.c',
        'misc.c',
        'print.c',
        'ptydata.c',
        'scrollback.c',
        'screen.c',
        'scrollbar.c',
        'tabs.c',
        'util.c',
        'version.c',
        'xstrings.c',
        'xtermcap.c',
        'VTPrsTbl.c',
    )
    xterm_sources += [vtparse_hin, builtin_icons_h]

    if wide_chars
        xterm_sources += files('charclass.c', 'precompose.c', 'wcwidth.c')
    endif
    if need_xutf8
        xterm_sources += files('xutf8.c')
    endif
    if tek4014
        xterm_sources += files('TekPrsTbl.c', 'Tekproc.c')
        xterm_sources += tekparse_hin
    endif
    if screen_dumps
        xterm_sources += files('html.c', 'svg.c')
    endif
    if sixel_graphics or regis_graphics
        xterm_sources += files('graphics.c')
    endif
    if sixel_graphics
        xterm_sources += files('graphics_sixel.c')
    endif
    if regis_graphics
        xterm_sources += files('graphics_regis.c')
        xterm_deps += cc.find_library('m', required: true)
    endif
    if trace
        xterm_sources += files('trace.c')
        xterm_sources += [vtparse_cin, tekparse_cin]
    endif

    executable(
        'xterm',
        xterm_sources,
        c_args: common_c_args,
        dependencies: xterm_deps,
        include_directories: inc,
        install: true,
    )

    executable(
        'resize',
        files('resize.c', 'version.c', 'xstrings.c'),
        c_args: common_c_args,
        dependencies: xterm_deps,
        include_directories: inc,
        install: true,
    )
endif
