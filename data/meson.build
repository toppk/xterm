datadir = get_option('datadir')
bindir = get_option('bindir')
mandir = get_option('mandir')
pixmaps_dir = get_option('prefix') / datadir / 'pixmaps'

install_data(
    'scripts/uxterm',
    'scripts/koi8rxterm',
    install_dir: bindir,
    install_mode: 'rwxr-xr-x',
)

install_data(
    'applications/xterm.desktop',
    'applications/uxterm.desktop',
    install_dir: datadir / 'applications',
)
install_data(
    'applications/xterm.appdata.xml',
    install_dir: datadir / 'metainfo',
)

install_data(
    'app-defaults/XTerm.ad',
    'app-defaults/UXTerm.ad',
    'app-defaults/KOI8RXTerm.ad',
    install_dir: app_defaults_dir,
    rename: ['XTerm', 'UXTerm', 'KOI8RXTerm'],
)
install_data(
    'app-defaults/XTerm-col.ad',
    install_dir: app_defaults_dir,
    rename: 'XTerm-color',
)

app_defaults_generator = files('../tools/generate/app-defaults.py')
foreach resource_class : ['UXTerm', 'KOI8RXTerm']
    custom_target(
        resource_class + '-color',
        input: 'app-defaults/XTerm-col.ad',
        output: resource_class + '-color',
        command: [
            python,
            app_defaults_generator,
            '@INPUT@',
            '@OUTPUT@',
            '--class',
            resource_class,
        ],
        install: true,
        install_dir: app_defaults_dir,
    )
endforeach

install_data(
    'icons/xterm.svg',
    'icons/xterm-color.svg',
    'icons/filled-xterm.svg',
    'icons/mini.xterm.svg',
    install_dir: datadir / 'icons/hicolor/scalable/apps',
)
install_data(
    'icons/xterm.png',
    'icons/xterm-color.png',
    'icons/filled-xterm.png',
    'icons/mini.xterm_48x48.png',
    install_dir: datadir / 'icons/hicolor/48x48/apps',
    rename: [
        'xterm.png',
        'xterm-color.png',
        'filled-xterm.png',
        'mini.xterm.png',
    ],
)
install_data(
    'icons/mini.xterm_16x16.png',
    install_dir: datadir / 'icons/hicolor/16x16/apps',
)
install_data(
    'icons/mini.xterm_32x32.png',
    install_dir: datadir / 'icons/hicolor/32x32/apps',
)
install_data(
    'icons/mini.xterm_256x256.png',
    install_dir: datadir / 'icons/hicolor/256x256/apps',
)

xpm_icons = files(
    'icons/filled-xterm_16x16.xpm',
    'icons/filled-xterm_32x32.xpm',
    'icons/filled-xterm_48x48.xpm',
    'icons/mini.xterm_16x16.xpm',
    'icons/mini.xterm_32x32.xpm',
    'icons/mini.xterm_48x48.xpm',
    'icons/terminal_48x48.xpm',
    'icons/xterm-color_16x16.xpm',
    'icons/xterm-color_32x32.xpm',
    'icons/xterm-color_48x48.xpm',
    'icons/xterm_16x16.xpm',
    'icons/xterm_32x32.xpm',
    'icons/xterm_48x48.xpm',
)
install_data(xpm_icons, install_dir: datadir / 'pixmaps')

install_data('termcap', 'terminfo', install_dir: datadir / 'xterm')

install_data(
    '../docs/README.i18n',
    '../docs/THANKS',
    '../docs/ctlseqs.txt',
    '../docs/xterm.log.html',
    install_dir: datadir / 'doc' / 'xterm',
)

tic = find_program('tic', required: false)
if tic.found()
    meson.add_install_script(
        find_program('sh'),
        files('../tools/install-terminfo'),
        tic,
        meson.current_source_dir() / 'terminfo',
        datadir,
        install_tag: 'runtime',
    )
endif

man_generator = files('../tools/generate/manpage.py')
version_header = files('../src/version.h')
manpage_args = [
    '--version-header',
    version_header,
    '--app-defaults',
    app_defaults_dir,
    '--pixmaps',
    pixmaps_dir,
    '--meta-sends-escape',
    meta_sends_escape ? 'true' : 'false',
    '--backarrow-key-is-bs',
    backarrow_key_is_bs ? 'true' : 'false',
    '--strings-max',
    (sixel_graphics or regis_graphics) ? '600000' : '20000',
]
foreach name : ['xterm', 'resize', 'uxterm', 'koi8rxterm']
    custom_target(
        name + '.1',
        input: '../docs/man/' + name + '.man',
        output: name + '.1',
        command: [python, man_generator, '@INPUT@', '@OUTPUT@'] + manpage_args,
        depend_files: version_header,
        install: true,
        install_dir: mandir / 'man1',
    )
endforeach
