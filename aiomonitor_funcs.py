"""مولّد تلقائياً — مكتبة aiomonitor لـ APL.

مكتبة aiomonitor للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية aiomonitor، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AIOMONITOR_FUNCS = {
    "يومونيتور_أنواع_تيرميناتيد_تاسك_معلومات": "aiomonitor.types.TerminatedTaskInfo",
    "يومونيتور_أنواع_فورمات_عنصر_أنواع": "aiomonitor.types.FormatItemTypes",
    "يومونيتور_أنواع_فورماتيد_تيرميناتيد_تاسك_معلومات": "aiomonitor.types.FormattedTerminatedTaskInfo",
    "يومونيتور_أنواع_فورماتيد_ستاك_عنصر": "aiomonitor.types.FormattedStackItem",
    "يومونيتور_أنواع_فورماتيد_ليف_تاسك_معلومات": "aiomonitor.types.FormattedLiveTaskInfo",
    "يومونيتور_أنواع_كانسيلاتيون_سلسلة": "aiomonitor.types.CancellationChain",
    "يومونيتور_تاسك_بريسيرف_تيرميناتيون_سجل": "aiomonitor.task.preserve_termination_log",
    "يومونيتور_تاسك_تراسيد_تاسك": "aiomonitor.task.TracedTask",
    "يومونيتور_تاسك_تراسيد_تاسك_جلب_تراك_يد": "aiomonitor.task.TracedTask.get_trace_id",
    "يومونيتور_تاسك_تراسيد_تاسك_كانسيل": "aiomonitor.task.TracedTask.cancel",
    "يومونيتور_تيرموي_كوماندس_الياس_جمّع_ميكسين": "aiomonitor.termui.commands.AliasGroupMixin",
    "يومونيتور_تيرموي_كوماندس_الياس_جمّع_ميكسين_جلب_كوماند": "aiomonitor.termui.commands.AliasGroupMixin.get_command",
    "يومونيتور_تيرموي_كوماندس_الياس_جمّع_ميكسين_جمّع": "aiomonitor.termui.commands.AliasGroupMixin.group",
    "يومونيتور_تيرموي_كوماندس_الياس_جمّع_ميكسين_فورمات_كوماندس": "aiomonitor.termui.commands.AliasGroupMixin.format_commands",
    "يومونيتور_تيرموي_كوماندس_الياس_جمّع_ميكسين_كوماند": "aiomonitor.termui.commands.AliasGroupMixin.command",
    "يومونيتور_تيرموي_كوماندس_اوتو_اسينك_كوماند_دون": "aiomonitor.termui.commands.auto_async_command_done",
    "يومونيتور_تيرموي_كوماندس_اوتو_كوماند_دون": "aiomonitor.termui.commands.auto_command_done",
    "يومونيتور_تيرموي_كوماندس_برينت_فيل": "aiomonitor.termui.commands.print_fail",
    "يومونيتور_تيرموي_كوماندس_برينت_وك": "aiomonitor.termui.commands.print_ok",
    "يومونيتور_تيرموي_كوماندس_كوستوم_هيلب_خيار": "aiomonitor.termui.commands.custom_help_option",
    "يومونيتور_تيرموي_كوماندس_ينتيراكت": "aiomonitor.termui.commands.interact",
    "يومونيتور_تيرموي_كومبليتيون_كليك_كومبليتير": "aiomonitor.termui.completion.ClickCompleter",
    "يومونيتور_تيرموي_كومبليتيون_كليك_كومبليتير_جلب_كومبليتيونس": "aiomonitor.termui.completion.ClickCompleter.get_completions",
    "يومونيتور_تيرموي_كومبليتيون_كومبليت_تاسك_يد": "aiomonitor.termui.completion.complete_task_id",
    "يومونيتور_تيرموي_كومبليتيون_كومبليت_تراك_يد": "aiomonitor.termui.completion.complete_trace_id",
    "يومونيتور_تيرموي_كومبليتيون_كومبليت_سيجنال_ناميس": "aiomonitor.termui.completion.complete_signal_names",
    "يومونيتور_تيلنيت_تيلنيت_كلينت": "aiomonitor.telnet.TelnetClient",
    "يومونيتور_تيلنيت_تيلنيت_كلينت_جلب_نمط": "aiomonitor.telnet.TelnetClient.get_mode",
    "يومونيتور_تيلنيت_تيلنيت_كلينت_ديتيرمين_نمط": "aiomonitor.telnet.TelnetClient.determine_mode",
    "يومونيتور_تيلنيت_تيلنيت_كلينت_ريستور_نمط": "aiomonitor.telnet.TelnetClient.restore_mode",
    "يومونيتور_تيلنيت_تيلنيت_كلينت_ضبط_نمط": "aiomonitor.telnet.TelnetClient.set_mode",
    "يومونيتور_تيلنيت_تيلنيت_كلينت_ينتيراكت": "aiomonitor.telnet.TelnetClient.interact",
    "يومونيتور_تيلنيت_نمط_ديف": "aiomonitor.telnet.ModeDef",
    "يومونيتور_كلي_اسينك_مونيتور_كلينت": "aiomonitor.cli.async_monitor_client",
    "يومونيتور_كلي_مونيتور_كلينت": "aiomonitor.cli.monitor_client",
    "يومونيتور_كلي_مين": "aiomonitor.cli.main",
    "يومونيتور_كونسول_أغلق": "aiomonitor.console.close",
    "يومونيتور_كونسول_بدء": "aiomonitor.console.start",
    "يومونيتور_كونسول_بروكسي": "aiomonitor.console.proxy",
    "يومونيتور_كونسول_كونسول_بروكسي": "aiomonitor.console.ConsoleProxy",
    "يومونيتور_كونسول_كونسول_بروكسي_ينتيراكت": "aiomonitor.console.ConsoleProxy.interact",
    "يومونيتور_مونيتور_بدء_مونيتور": "aiomonitor.monitor.start_monitor",
    "يومونيتور_مونيتور_تاسك_حسب_يد": "aiomonitor.monitor.task_by_id",
    "يومونيتور_مونيتور_كانسيل_تاسك": "aiomonitor.monitor.cancel_task",
    "يومونيتور_مونيتور_مونيتور": "aiomonitor.monitor.Monitor",
    "يومونيتور_مونيتور_مونيتور_أغلق": "aiomonitor.monitor.Monitor.close",
    "يومونيتور_مونيتور_مونيتور_بدء": "aiomonitor.monitor.Monitor.start",
    "يومونيتور_مونيتور_مونيتور_فورمات_تيرميناتيد_تاسك_ستاك": "aiomonitor.monitor.Monitor.format_terminated_task_stack",
    "يومونيتور_مونيتور_مونيتور_فورمات_تيرميناتيد_تاسك_قائمة": "aiomonitor.monitor.Monitor.format_terminated_task_list",
    "يومونيتور_مونيتور_مونيتور_فورمات_رونينج_تاسك_ستاك": "aiomonitor.monitor.Monitor.format_running_task_stack",
    "يومونيتور_مونيتور_مونيتور_فورمات_رونينج_تاسك_قائمة": "aiomonitor.monitor.Monitor.format_running_task_list",
    "يومونيتور_مونيتور_مونيتور_كانسيل_مونيتوريد_تاسك": "aiomonitor.monitor.Monitor.cancel_monitored_task",
    "يومونيتور_وتيلس_جلب_افتراضي_ارجس": "aiomonitor.utils.get_default_args",
    "يومونيتور_ويبوي_اب_تاسك_أنواع": "aiomonitor.webui.app.TaskTypes",
    "يومونيتور_ويبوي_اب_تاسك_نوع_بارامس": "aiomonitor.webui.app.TaskTypeParams",
    "يومونيتور_ويبوي_اب_تاسك_نوع_بارامس_جلب_تشيكير": "aiomonitor.webui.app.TaskTypeParams.get_checker",
    "يومونيتور_ويبوي_اب_تاسك_يد_بارامس": "aiomonitor.webui.app.TaskIdParams",
    "يومونيتور_ويبوي_اب_تاسك_يد_بارامس_جلب_تشيكير": "aiomonitor.webui.app.TaskIdParams.get_checker",
    "يومونيتور_ويبوي_اب_جلب_تاسك_عدد": "aiomonitor.webui.app.get_task_count",
    "يومونيتور_ويبوي_اب_جلب_تيرميناتيد_تاسك_قائمة": "aiomonitor.webui.app.get_terminated_task_list",
    "يومونيتور_ويبوي_اب_جلب_فيرسيون": "aiomonitor.webui.app.get_version",
    "يومونيتور_ويبوي_اب_جلب_ليف_تاسك_قائمة": "aiomonitor.webui.app.get_live_task_list",
    "يومونيتور_ويبوي_اب_جلب_نافيجاتيون_معلومات": "aiomonitor.webui.app.get_navigation_info",
    "يومونيتور_ويبوي_اب_شو_اباوت_باج": "aiomonitor.webui.app.show_about_page",
    "يومونيتور_ويبوي_اب_شو_تراك_باج": "aiomonitor.webui.app.show_trace_page",
    "يومونيتور_ويبوي_اب_شو_قائمة_باج": "aiomonitor.webui.app.show_list_page",
    "يومونيتور_ويبوي_اب_قائمة_صفّي_بارامس": "aiomonitor.webui.app.ListFilterParams",
    "يومونيتور_ويبوي_اب_قائمة_صفّي_بارامس_جلب_تشيكير": "aiomonitor.webui.app.ListFilterParams.get_checker",
    "يومونيتور_ويبوي_اب_كانسيل_تاسك": "aiomonitor.webui.app.cancel_task",
    "يومونيتور_ويبوي_اب_نافيجاتيون_عنصر": "aiomonitor.webui.app.NavigationItem",
    "يومونيتور_ويبوي_اب_ويب_UI_كونتيكست": "aiomonitor.webui.app.WebUIContext",
    "يومونيتور_ويبوي_اب_ينيت_ويبوي": "aiomonitor.webui.app.init_webui",
    "يومونيتور_ويبوي_وتيلس_API_بارامس": "aiomonitor.webui.utils.APIParams",
    "يومونيتور_ويبوي_وتيلس_API_بارامس_تشيك": "aiomonitor.webui.utils.APIParams.check",
    "يومونيتور_ويبوي_وتيلس_API_بارامس_جلب_تشيكير": "aiomonitor.webui.utils.APIParams.get_checker",
    "يومونيتور_ويبوي_وتيلس_تشيك_بارامس": "aiomonitor.webui.utils.check_params",
    "يومونيتور_يكسيبتيونس_ميسينج_تاسك": "aiomonitor.exceptions.MissingTask",
}

AIOMONITOR_CONSTS = {
    "يومونيتور_أنواع_فورمات_عنصر_أنواع_كونتينت": "aiomonitor.types.FormatItemTypes.CONTENT",
    "يومونيتور_أنواع_فورمات_عنصر_أنواع_هيدير": "aiomonitor.types.FormatItemTypes.HEADER",
    "يومونيتور_تيرموي_كوماندس_TYPE_تشيكينج": "aiomonitor.termui.commands.TYPE_CHECKING",
    "يومونيتور_تيرموي_كومبليتيون_TYPE_تشيكينج": "aiomonitor.termui.completion.TYPE_CHECKING",
    "يومونيتور_كلي_مونيتور_HOST": "aiomonitor.cli.MONITOR_HOST",
    "يومونيتور_كلي_مونيتور_تيرموي_PORT": "aiomonitor.cli.MONITOR_TERMUI_PORT",
    "يومونيتور_كونتيكست_TYPE_تشيكينج": "aiomonitor.context.TYPE_CHECKING",
    "يومونيتور_كونسول_PORT": "aiomonitor.CONSOLE_PORT",
    "يومونيتور_مونيتور_HOST": "aiomonitor.MONITOR_HOST",
    "يومونيتور_مونيتور_PORT": "aiomonitor.MONITOR_PORT",
    "يومونيتور_مونيتور_WEBUI_PORT": "aiomonitor.MONITOR_WEBUI_PORT",
    "يومونيتور_مونيتور_تيرموي_PORT": "aiomonitor.MONITOR_TERMUI_PORT",
    "يومونيتور_مونيتور_كونسول_PORT": "aiomonitor.monitor.CONSOLE_PORT",
    "يومونيتور_مونيتور_مونيتور_HOST": "aiomonitor.monitor.MONITOR_HOST",
    "يومونيتور_مونيتور_مونيتور_WEBUI_PORT": "aiomonitor.monitor.MONITOR_WEBUI_PORT",
    "يومونيتور_مونيتور_مونيتور_تيرموي_PORT": "aiomonitor.monitor.MONITOR_TERMUI_PORT",
    "يومونيتور_ويبوي_اب_TYPE_تشيكينج": "aiomonitor.webui.app.TYPE_CHECKING",
    "يومونيتور_ويبوي_اب_تاسك_أنواع_تيرميناتيد": "aiomonitor.webui.app.TaskTypes.TERMINATED",
    "يومونيتور_ويبوي_اب_تاسك_أنواع_رونينج": "aiomonitor.webui.app.TaskTypes.RUNNING",
}

IMPORT_MODULES = ['aiomonitor', 'aiomonitor.cli', 'aiomonitor.console', 'aiomonitor.context', 'aiomonitor.exceptions', 'aiomonitor.monitor', 'aiomonitor.task', 'aiomonitor.telnet', 'aiomonitor.termui.commands', 'aiomonitor.termui.completion', 'aiomonitor.types', 'aiomonitor.utils', 'aiomonitor.webui.app', 'aiomonitor.webui.utils']
IMPORT_CHECK = r"(?<![\w.])(?:aiomonitor)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AIOMONITOR_HELP = [
    "# aiomonitor - مكتبة aiomonitor للغة APL",
]

_AIOMONITOR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _aiomonitor_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AIOMONITOR_CONSTS:
        return AIOMONITOR_CONSTS[word]
    if word in AIOMONITOR_FUNCS:
        return AIOMONITOR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AIOMONITOR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AIOMONITOR_TOKEN.sub(_aiomonitor_replace, text)
