project(
    'xterm',
    'c',
    meson_version: '>= 1.3',
    default_options: [
        'c_std=c11',
        'warning_level=3',
        'werror=true',
    ],
)

cc = meson.get_compiler('c')
python = import('python').find_installation()

add_project_arguments(
    cc.get_supported_arguments(
        '-D_DEFAULT_SOURCE',
        '-Wdeclaration-after-statement',
        '-Wshadow',
        '-Wstrict-prototypes',
        '-Wswitch-enum',
        '-Wundef',
        '-Wno-unknown-pragmas',
    ),
    language: 'c',
)

conf = configuration_data()
conf.set('included_xtermcfg_h', 1)
conf.set('CC_HAS_PROTOS', 1)
conf.set_quoted('DFT_DECID', '420')
conf.set_quoted('DFT_TERMTYPE', 'xterm')
conf.set('XTERM_ERASE', 'ANSI_BS')
conf.set('SIG_ATOMIC_T', 'volatile sig_atomic_t')
conf.set('STDC_NORETURN', '_Noreturn')
conf.set('TIME_WITH_SYS_TIME', 1)
conf.set('NO_XPOLL_H', 1)
conf.set('DISABLE_SETUID', 1)
conf.set('DISABLE_SETGID', 1)

header_checks = {
    'HAVE_LASTLOG_H': 'lastlog.h',
    'HAVE_NCURSES_CURSES_H': 'ncurses/curses.h',
    'HAVE_NCURSES_TERM_H': 'ncurses/term.h',
    'HAVE_PATHS_H': 'paths.h',
    'HAVE_PTY_H': 'pty.h',
    'HAVE_STDINT_H': 'stdint.h',
    'HAVE_STDLIB_H': 'stdlib.h',
    'HAVE_STDNORETURN_H': 'stdnoreturn.h',
    'HAVE_SYS_PARAM_H': 'sys/param.h',
    'HAVE_SYS_TIME_H': 'sys/time.h',
    'HAVE_SYS_TTYDEFAULTS_H': 'sys/ttydefaults.h',
    'HAVE_SYS_WAIT_H': 'sys/wait.h',
    'HAVE_TERMCAP_H': 'termcap.h',
    'HAVE_TERM_H': 'term.h',
    'HAVE_TERMIOS_H': 'termios.h',
    'HAVE_UNISTD_H': 'unistd.h',
    'HAVE_WCHAR_H': 'wchar.h',
}
foreach macro, header : header_checks
    if cc.has_header(header)
        conf.set(macro, 1)
    endif
endforeach

# sys/ptem.h is a System V STREAMS interface, not a Linux interface.
if host_machine.system() != 'linux' and cc.has_header('sys/ptem.h')
    conf.set('HAVE_SYS_PTEM_H', 1)
endif

function_checks = {
    'HAVE_CLOCK_GETTIME': 'clock_gettime',
    'HAVE_ENDUSERSHELL': 'endusershell',
    'HAVE_GETHOSTNAME': 'gethostname',
    'HAVE_GETLOGIN': 'getlogin',
    'HAVE_GETUSERSHELL': 'getusershell',
    'HAVE_GRANTPT': 'grantpt',
    'HAVE_INITGROUPS': 'initgroups',
    'HAVE_MKDTEMP': 'mkdtemp',
    'HAVE_MKSTEMP': 'mkstemp',
    'HAVE_POSIX_OPENPT': 'posix_openpt',
    'HAVE_PTSNAME': 'ptsname',
    'HAVE_PUTENV': 'putenv',
    'HAVE_SCHED_YIELD': 'sched_yield',
    'HAVE_SETITIMER': 'setitimer',
    'HAVE_SETPGID': 'setpgid',
    'HAVE_SETSID': 'setsid',
    'HAVE_STRFTIME': 'strftime',
    'HAVE_TCGETATTR': 'tcgetattr',
    'HAVE_UNSETENV': 'unsetenv',
    'HAVE_WAITPID': 'waitpid',
    'HAVE_WCSWIDTH': 'wcswidth',
    'HAVE_WCWIDTH': 'wcwidth',
}
foreach macro, function : function_checks
    if cc.has_function(function)
        conf.set(macro, 1)
    endif
endforeach

if cc.has_function('nl_langinfo', prefix: '#include <langinfo.h>')
    conf.set('HAVE_LANGINFO_CODESET', 1)
endif

ncurses_dep = dependency('ncurses', required: true)
conf.set('USE_TERMINFO', 1)
if cc.has_function('tigetstr', dependencies: ncurses_dep)
    conf.set('HAVE_TIGETSTR', 1)
endif
if cc.has_function('use_extended_names', dependencies: ncurses_dep)
    conf.set('HAVE_USE_EXTENDED_NAMES', 1)
endif

if host_machine.system() == 'linux'
    conf.set('HAVE_UTMP', 1)
    conf.set('HAVE_UTMP_UT_HOST', 1)
    conf.set('HAVE_UTMP_UT_SESSION', 1)
    conf.set('HAVE_UTMP_UT_XSTATUS', 1)
    conf.set('HAVE_UTMP_UT_XTIME', 1)
    conf.set('HAVE_GRANTPT_PTY_ISATTY', 1)
    conf.set('HAVE_POSIX_SAVED_IDS', 1)
    conf.set('USE_LASTLOG', 1)
    conf.set('USE_POSIX_WAIT', 1)
    conf.set('USE_STRUCT_LASTLOG', 1)
    conf.set('USE_SYSV_UTMP', 1)
    conf.set('ut_xstatus', 'ut_exit.e_exit')
    conf.set('ut_xtime', 'ut_tv.tv_sec')
endif

wide_chars = get_option('wide-chars')
tek4014 = get_option('tek4014')
sixel_graphics = get_option('sixel-graphics')
regis_graphics = get_option('regis-graphics')
screen_dumps = get_option('screen-dumps')
builtin_xpms = get_option('builtin-xpms')
trace = get_option('trace')
meta_sends_escape = get_option('meta-sends-escape')
backarrow_key_is_bs = get_option('backarrow-key-is-bs')
logging = get_option('logging')

spawn_new_terminal_option = get_option('spawn-new-terminal')
spawn_new_terminal = (
    host_machine.system() == 'linux'
    and not spawn_new_terminal_option.disabled()
)
if spawn_new_terminal_option.enabled() and not spawn_new_terminal
    error('The spawn-new-terminal option requires Linux procfs')
endif

conf.set('OPT_256_COLORS', 1)
conf.set('OPT_DIRECT_COLOR', 1)
conf.set('OPT_BLOCK_SELECT', 0)
conf.set('OPT_BUILTIN_XPMS', builtin_xpms ? 1 : 0)
conf.set('OPT_PTY_HANDSHAKE', 1)
conf.set('OPT_READLINE', 1)
conf.set('OPT_RESIZE_ADJUST', 1)
conf.set('OPT_SCREEN_DUMPS', screen_dumps ? 1 : 0)
conf.set('OPT_TEK4014', tek4014 ? 1 : 0)
conf.set('OPT_TRACE', trace ? 1 : 0)
conf.set('OPT_WIDE_CHARS', wide_chars ? 1 : 0)
conf.set('OPT_SIXEL_GRAPHICS', sixel_graphics ? 1 : 0)
conf.set('OPT_REGIS_GRAPHICS', regis_graphics ? 1 : 0)
conf.set('OPT_GRAPHICS', (sixel_graphics or regis_graphics) ? 1 : 0)
conf.set('OPT_PRINT_GRAPHICS', 0)
conf.set('SCROLLBAR_RIGHT', 1)
conf.set('DEF_META_SENDS_ESC', meta_sends_escape ? 1 : 0)
conf.set('DEF_BACKARO_BS', backarrow_key_is_bs ? 1 : 0)
conf.set('OPT_EXEC_XTERM', spawn_new_terminal ? 1 : 0)
if spawn_new_terminal
    conf.set_quoted('PROCFS_ROOT', '/proc')
endif
if logging
    conf.set('ALLOWLOGGING', 1)
endif

xterm_option = get_option('xterm')
build_xterm = false
need_xutf8 = false
xterm_deps = [ncurses_dep]

if not xterm_option.disabled()
    x11_dep = dependency('x11', required: xterm_option)
    xt_dep = dependency('xt', required: xterm_option)
    xext_dep = dependency('xext', required: xterm_option)

    xaw_dep = dependency('xaw7', required: false)
    if not xaw_dep.found()
        xaw_dep = cc.find_library('Xaw', required: false)
    endif
    xmu_dep = dependency('xmu', required: false)
    if not xmu_dep.found()
        xmu_dep = cc.find_library('Xmu', required: false)
    endif

    have_xaw_header = cc.has_header(
        'X11/Xaw/SimpleMenu.h',
        dependencies: x11_dep,
    )
    have_xmu_header = cc.has_header('X11/Xmu/Atoms.h', dependencies: x11_dep)
    have_required_x = (
        x11_dep.found()
        and xt_dep.found()
        and xext_dep.found()
        and xaw_dep.found()
        and xmu_dep.found()
        and have_xaw_header
        and have_xmu_header
    )

    if xterm_option.enabled() and not have_required_x
        error(
            'xterm requires the Xt, Xaw, Xmu, X11, and Xext development packages',
        )
    endif

    if have_required_x
        build_xterm = true
        xterm_deps += [x11_dep, xt_dep, xext_dep, xaw_dep, xmu_dep]
        conf.set('HAVE_LIB_XAW', 1)
        need_xutf8 = not cc.has_function(
            'Xutf8LookupString',
            dependencies: x11_dep,
        )

        x_header_checks = {
            'HAVE_X11_DECKEYSYM_H': 'X11/DECkeysym.h',
            'HAVE_X11_SUNKEYSYM_H': 'X11/Sunkeysym.h',
            'HAVE_X11_TRANSLATEI_H': 'X11/TranslateI.h',
            'HAVE_X11_XF86KEYSYM_H': 'X11/XF86keysym.h',
            'HAVE_X11_XKBLIB_H': 'X11/XKBlib.h',
            'HAVE_X11_XPOLL_H': 'X11/Xpoll.h',
            'HAVE_X11_EXTENSIONS_XKB_H': 'X11/extensions/XKB.h',
        }
        foreach macro, header : x_header_checks
            if cc.has_header(header, dependencies: x11_dep)
                conf.set(macro, 1)
            endif
        endforeach

        if cc.has_function('XkbKeycodeToKeysym', dependencies: x11_dep)
            conf.set('HAVE_XKBKEYCODETOKEYSYM', 1)
        endif
        if cc.has_function('XkbQueryExtension', dependencies: x11_dep)
            conf.set('HAVE_XKBQUERYEXTENSION', 1)
        endif
        # Modern Linux X11 development packages do not ship this legacy
        # convenience header. xterm provides fallback bell identifiers.
        if (host_machine.system() != 'linux'
                and cc.has_header(
                    'X11/extensions/XKBbells.h',
                    dependencies: x11_dep,
                ))
            conf.set('HAVE_XKB_BELL_EXT', 1)
        endif

        pcre2_dep = dependency('libpcre2-posix', required: get_option('pcre2'))
        if pcre2_dep.found()
            xterm_deps += pcre2_dep
            conf.set('HAVE_LIB_PCRE2', 1)
            conf.set('HAVE_PCRE2POSIX_H', 1)
            conf.set('HAVE_PCRE2REGCOMP', 1)
        endif
        conf.set('OPT_SELECT_REGEX', 1)

        xft_dep = dependency('xft', required: get_option('freetype'))
        if xft_dep.found()
            fontconfig_dep = dependency('fontconfig', required: true)
            freetype_dep = dependency('freetype2', required: true)
            xrender_dep = dependency('xrender', required: true)
            xterm_deps += [xft_dep, fontconfig_dep, freetype_dep, xrender_dep]
            conf.set('XRENDERFONT', 1)
            conf.set('HAVE_TYPE_FCCHAR32', 1)
            conf.set('HAVE_TYPE_XFTCHARSPEC', 1)
            if cc.has_function('XftDrawSetClip', dependencies: xft_dep)
                conf.set('HAVE_XFTDRAWSETCLIP', 1)
            endif
            if cc.has_function('XftDrawSetClipRectangles', dependencies: xft_dep)
                conf.set('HAVE_XFTDRAWSETCLIPRECTANGLES', 1)
            endif
        endif

        xinerama_dep = dependency('xinerama', required: get_option('xinerama'))
        if xinerama_dep.found()
            xterm_deps += xinerama_dep
            conf.set('HAVE_X11_EXTENSIONS_XINERAMA_H', 1)
        endif

        xcursor_dep = dependency('xcursor', required: get_option('xcursor'))
        if xcursor_dep.found()
            xterm_deps += xcursor_dep
            conf.set('HAVE_LIB_XCURSOR', 1)
        endif

        xpm_dep = dependency('xpm', required: false)
        if not xpm_dep.found()
            xpm_dep = cc.find_library('Xpm', required: false)
        endif
        have_xpm = xpm_dep.found() and cc.has_header(
            'X11/xpm.h',
            dependencies: x11_dep,
        )
        if get_option('xpm').enabled() and not have_xpm
            error('The xpm option requires the libXpm development package')
        endif
        if have_xpm and not get_option('xpm').disabled()
            xterm_deps += xpm_dep
            conf.set('HAVE_LIBXPM', 1)
        endif

        xdbe_header = cc.has_header(
            'X11/extensions/Xdbe.h',
            dependencies: xext_dep,
        )
        xdbe_function = cc.has_function(
            'XdbeSwapBuffers',
            dependencies: xext_dep,
        )
        have_xdbe = xdbe_header and xdbe_function
        if get_option('double-buffer').enabled() and not have_xdbe
            error(
                'The double-buffer option requires the Xext DBE headers and library',
            )
        endif
        if have_xdbe and not get_option('double-buffer').disabled()
            conf.set('HAVE_X11_EXTENSIONS_XDBE_H', 1)
            conf.set('HAVE_XDBESWAPBUFFERS', 1)
        endif

        sm_dep = dependency('sm', required: false)
        ice_dep = dependency('ice', required: false)
        if sm_dep.found() and ice_dep.found()
            xterm_deps += [sm_dep, ice_dep]
        else
            conf.set('OPT_SESSION_MGT', 0)
        endif

        if host_machine.system() == 'linux'
            utempter_dep = cc.find_library('utempter', required: false)
        else
            utempter_dep = dependency('libutempter', required: false)
            if not utempter_dep.found()
                utempter_dep = cc.find_library('utempter', required: false)
            endif
        endif
        have_utempter = utempter_dep.found() and cc.has_header('utempter.h')
        if get_option('utempter').enabled() and not have_utempter
            error(
                'The utempter option requires the libutempter development package',
            )
        endif
        if have_utempter and not get_option('utempter').disabled()
            xterm_deps += utempter_dep
            conf.set('USE_UTEMPTER', 1)
        endif
    endif
endif

luit = find_program(['luit', 'bluit'], required: get_option('luit'))
if wide_chars and luit.found()
    conf.set('OPT_LUIT_PROG', 1)
    conf.set_quoted('LUIT_PATH', luit.full_path())
else
    conf.set('OPT_LUIT_PROG', 0)
endif

app_defaults_dir = get_option('app-defaults-dir')
if app_defaults_dir == ''
    fallback_app_defaults_dir = (
        get_option('prefix')
        / get_option('datadir')
        / 'X11/app-defaults'
    )
    if build_xterm
        app_defaults_dir = xt_dep.get_variable(
            pkgconfig: 'appdefaultdir',
            default_value: fallback_app_defaults_dir,
        )
    else
        app_defaults_dir = fallback_app_defaults_dir
    endif
endif

configure_file(output: 'xtermcfg.h', configuration: conf)

inc = include_directories('.', 'src')

subdir('src')
subdir('tests')
subdir('data')

summary(
    {
        'xterm': build_xterm,
        'wide characters': wide_chars,
        'Tektronix 4014': tek4014,
        'sixel graphics': sixel_graphics,
        'ReGIS graphics': regis_graphics,
        'screen dumps': screen_dumps,
        'Meta sends Escape': meta_sends_escape,
        'backarrow sends BS': backarrow_key_is_bs,
        'spawn new terminal': spawn_new_terminal,
        'session logging': logging,
        'app-defaults': app_defaults_dir,
        'strict warnings': get_option('werror'),
    },
    section: 'Build configuration',
)
