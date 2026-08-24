test_wcwidth_exe = executable(
    'test_wcwidth',
    '../src/wcwidth.c',
    c_args: ['-D_XOPEN_SOURCE=600', '-DHAVE_CONFIG_H', '-DTEST_DRIVER'],
    include_directories: inc,
)
test(
    'wcwidth ASCII agreement',
    test_wcwidth_exe,
    args: ['-m', '32-126'],
    suite: 'unit',
)

if build_xterm
    test_charclass_exe = executable(
        'test_charclass',
        '../src/charclass.c',
        c_args: common_c_args + ['-DTEST_DRIVER'],
        dependencies: xterm_deps,
        include_directories: inc,
    )
    test('character classes', test_charclass_exe, suite: 'unit')

    test_ptydata_exe = executable(
        'test_ptydata',
        '../src/ptydata.c',
        c_args: common_c_args + ['-DTEST_DRIVER'],
        dependencies: xterm_deps,
        include_directories: inc,
    )
    test('PTY data paths', test_ptydata_exe, args: ['-a'], suite: 'unit')
endif
