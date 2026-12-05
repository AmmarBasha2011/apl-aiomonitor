# مكتبة aiomonitor للغة APL

مكتبة aiomonitor للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `aiomonitor`.

## التثبيت

```
عمار مكتبة تحميل aiomonitor
```

أو من داخل مشروعك:

```apl
استورد aiomonitor
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `aiomonitor`، فلازم تكون متسطبة:

```
pip install aiomonitor
```

## الكلمات اللي بتضيفها

**96 عنصراً عربياً** (الدوال: 77، الثوابت: 19).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يومونيتور_أنواع_تيرميناتيد_تاسك_معلومات` | `aiomonitor.types.TerminatedTaskInfo` | دالة |
| `يومونيتور_أنواع_فورمات_عنصر_أنواع` | `aiomonitor.types.FormatItemTypes` | دالة |
| `يومونيتور_أنواع_فورماتيد_تيرميناتيد_تاسك_معلومات` | `aiomonitor.types.FormattedTerminatedTaskInfo` | دالة |
| `يومونيتور_أنواع_فورماتيد_ستاك_عنصر` | `aiomonitor.types.FormattedStackItem` | دالة |
| `يومونيتور_أنواع_فورماتيد_ليف_تاسك_معلومات` | `aiomonitor.types.FormattedLiveTaskInfo` | دالة |
| `يومونيتور_أنواع_كانسيلاتيون_سلسلة` | `aiomonitor.types.CancellationChain` | دالة |
| `يومونيتور_تاسك_بريسيرف_تيرميناتيون_سجل` | `aiomonitor.task.preserve_termination_log` | دالة |
| `يومونيتور_تاسك_تراسيد_تاسك` | `aiomonitor.task.TracedTask` | دالة |
| `يومونيتور_تاسك_تراسيد_تاسك_جلب_تراك_يد` | `aiomonitor.task.TracedTask.get_trace_id` | دالة |
| `يومونيتور_تاسك_تراسيد_تاسك_كانسيل` | `aiomonitor.task.TracedTask.cancel` | دالة |
| `يومونيتور_تيرموي_كوماندس_الياس_جمّع_ميكسين` | `aiomonitor.termui.commands.AliasGroupMixin` | دالة |
| `يومونيتور_تيرموي_كوماندس_الياس_جمّع_ميكسين_جلب_كوماند` | `aiomonitor.termui.commands.AliasGroupMixin.get_command` | دالة |
| `يومونيتور_تيرموي_كوماندس_الياس_جمّع_ميكسين_جمّع` | `aiomonitor.termui.commands.AliasGroupMixin.group` | دالة |
| `يومونيتور_تيرموي_كوماندس_الياس_جمّع_ميكسين_فورمات_كوماندس` | `aiomonitor.termui.commands.AliasGroupMixin.format_commands` | دالة |
| `يومونيتور_تيرموي_كوماندس_الياس_جمّع_ميكسين_كوماند` | `aiomonitor.termui.commands.AliasGroupMixin.command` | دالة |
| `يومونيتور_تيرموي_كوماندس_اوتو_اسينك_كوماند_دون` | `aiomonitor.termui.commands.auto_async_command_done` | دالة |
| `يومونيتور_تيرموي_كوماندس_اوتو_كوماند_دون` | `aiomonitor.termui.commands.auto_command_done` | دالة |
| `يومونيتور_تيرموي_كوماندس_برينت_فيل` | `aiomonitor.termui.commands.print_fail` | دالة |
| `يومونيتور_تيرموي_كوماندس_برينت_وك` | `aiomonitor.termui.commands.print_ok` | دالة |
| `يومونيتور_تيرموي_كوماندس_كوستوم_هيلب_خيار` | `aiomonitor.termui.commands.custom_help_option` | دالة |
| `يومونيتور_تيرموي_كوماندس_ينتيراكت` | `aiomonitor.termui.commands.interact` | دالة |
| `يومونيتور_تيرموي_كومبليتيون_كليك_كومبليتير` | `aiomonitor.termui.completion.ClickCompleter` | دالة |
| `يومونيتور_تيرموي_كومبليتيون_كليك_كومبليتير_جلب_كومبليتيونس` | `aiomonitor.termui.completion.ClickCompleter.get_completions` | دالة |
| `يومونيتور_تيرموي_كومبليتيون_كومبليت_تاسك_يد` | `aiomonitor.termui.completion.complete_task_id` | دالة |
| `يومونيتور_تيرموي_كومبليتيون_كومبليت_تراك_يد` | `aiomonitor.termui.completion.complete_trace_id` | دالة |
| `يومونيتور_تيرموي_كومبليتيون_كومبليت_سيجنال_ناميس` | `aiomonitor.termui.completion.complete_signal_names` | دالة |
| `يومونيتور_تيلنيت_تيلنيت_كلينت` | `aiomonitor.telnet.TelnetClient` | دالة |
| `يومونيتور_تيلنيت_تيلنيت_كلينت_جلب_نمط` | `aiomonitor.telnet.TelnetClient.get_mode` | دالة |
| `يومونيتور_تيلنيت_تيلنيت_كلينت_ديتيرمين_نمط` | `aiomonitor.telnet.TelnetClient.determine_mode` | دالة |
| `يومونيتور_تيلنيت_تيلنيت_كلينت_ريستور_نمط` | `aiomonitor.telnet.TelnetClient.restore_mode` | دالة |
| `يومونيتور_تيلنيت_تيلنيت_كلينت_ضبط_نمط` | `aiomonitor.telnet.TelnetClient.set_mode` | دالة |
| `يومونيتور_تيلنيت_تيلنيت_كلينت_ينتيراكت` | `aiomonitor.telnet.TelnetClient.interact` | دالة |
| `يومونيتور_تيلنيت_نمط_ديف` | `aiomonitor.telnet.ModeDef` | دالة |
| `يومونيتور_كلي_اسينك_مونيتور_كلينت` | `aiomonitor.cli.async_monitor_client` | دالة |
| `يومونيتور_كلي_مونيتور_كلينت` | `aiomonitor.cli.monitor_client` | دالة |
| `يومونيتور_كلي_مين` | `aiomonitor.cli.main` | دالة |
| `يومونيتور_كونسول_أغلق` | `aiomonitor.console.close` | دالة |
| `يومونيتور_كونسول_بدء` | `aiomonitor.console.start` | دالة |
| `يومونيتور_كونسول_بروكسي` | `aiomonitor.console.proxy` | دالة |
| `يومونيتور_كونسول_كونسول_بروكسي` | `aiomonitor.console.ConsoleProxy` | دالة |
| `يومونيتور_كونسول_كونسول_بروكسي_ينتيراكت` | `aiomonitor.console.ConsoleProxy.interact` | دالة |
| `يومونيتور_مونيتور_بدء_مونيتور` | `aiomonitor.monitor.start_monitor` | دالة |
| `يومونيتور_مونيتور_تاسك_حسب_يد` | `aiomonitor.monitor.task_by_id` | دالة |
| `يومونيتور_مونيتور_كانسيل_تاسك` | `aiomonitor.monitor.cancel_task` | دالة |
| `يومونيتور_مونيتور_مونيتور` | `aiomonitor.monitor.Monitor` | دالة |
| `يومونيتور_مونيتور_مونيتور_أغلق` | `aiomonitor.monitor.Monitor.close` | دالة |
| `يومونيتور_مونيتور_مونيتور_بدء` | `aiomonitor.monitor.Monitor.start` | دالة |
| `يومونيتور_مونيتور_مونيتور_فورمات_تيرميناتيد_تاسك_ستاك` | `aiomonitor.monitor.Monitor.format_terminated_task_stack` | دالة |
| `يومونيتور_مونيتور_مونيتور_فورمات_تيرميناتيد_تاسك_قائمة` | `aiomonitor.monitor.Monitor.format_terminated_task_list` | دالة |
| `يومونيتور_مونيتور_مونيتور_فورمات_رونينج_تاسك_ستاك` | `aiomonitor.monitor.Monitor.format_running_task_stack` | دالة |
| `يومونيتور_مونيتور_مونيتور_فورمات_رونينج_تاسك_قائمة` | `aiomonitor.monitor.Monitor.format_running_task_list` | دالة |
| `يومونيتور_مونيتور_مونيتور_كانسيل_مونيتوريد_تاسك` | `aiomonitor.monitor.Monitor.cancel_monitored_task` | دالة |
| `يومونيتور_وتيلس_جلب_افتراضي_ارجس` | `aiomonitor.utils.get_default_args` | دالة |
| `يومونيتور_ويبوي_اب_تاسك_أنواع` | `aiomonitor.webui.app.TaskTypes` | دالة |
| `يومونيتور_ويبوي_اب_تاسك_نوع_بارامس` | `aiomonitor.webui.app.TaskTypeParams` | دالة |
| `يومونيتور_ويبوي_اب_تاسك_نوع_بارامس_جلب_تشيكير` | `aiomonitor.webui.app.TaskTypeParams.get_checker` | دالة |
| `يومونيتور_ويبوي_اب_تاسك_يد_بارامس` | `aiomonitor.webui.app.TaskIdParams` | دالة |
| `يومونيتور_ويبوي_اب_تاسك_يد_بارامس_جلب_تشيكير` | `aiomonitor.webui.app.TaskIdParams.get_checker` | دالة |
| `يومونيتور_ويبوي_اب_جلب_تاسك_عدد` | `aiomonitor.webui.app.get_task_count` | دالة |
| `يومونيتور_ويبوي_اب_جلب_تيرميناتيد_تاسك_قائمة` | `aiomonitor.webui.app.get_terminated_task_list` | دالة |
| `يومونيتور_ويبوي_اب_جلب_فيرسيون` | `aiomonitor.webui.app.get_version` | دالة |
| `يومونيتور_ويبوي_اب_جلب_ليف_تاسك_قائمة` | `aiomonitor.webui.app.get_live_task_list` | دالة |
| `يومونيتور_ويبوي_اب_جلب_نافيجاتيون_معلومات` | `aiomonitor.webui.app.get_navigation_info` | دالة |
| `يومونيتور_ويبوي_اب_شو_اباوت_باج` | `aiomonitor.webui.app.show_about_page` | دالة |
| `يومونيتور_ويبوي_اب_شو_تراك_باج` | `aiomonitor.webui.app.show_trace_page` | دالة |
| `يومونيتور_ويبوي_اب_شو_قائمة_باج` | `aiomonitor.webui.app.show_list_page` | دالة |
| `يومونيتور_ويبوي_اب_قائمة_صفّي_بارامس` | `aiomonitor.webui.app.ListFilterParams` | دالة |
| `يومونيتور_ويبوي_اب_قائمة_صفّي_بارامس_جلب_تشيكير` | `aiomonitor.webui.app.ListFilterParams.get_checker` | دالة |
| `يومونيتور_ويبوي_اب_كانسيل_تاسك` | `aiomonitor.webui.app.cancel_task` | دالة |
| `يومونيتور_ويبوي_اب_نافيجاتيون_عنصر` | `aiomonitor.webui.app.NavigationItem` | دالة |
| `يومونيتور_ويبوي_اب_ويب_UI_كونتيكست` | `aiomonitor.webui.app.WebUIContext` | دالة |
| `يومونيتور_ويبوي_اب_ينيت_ويبوي` | `aiomonitor.webui.app.init_webui` | دالة |
| `يومونيتور_ويبوي_وتيلس_API_بارامس` | `aiomonitor.webui.utils.APIParams` | دالة |
| `يومونيتور_ويبوي_وتيلس_API_بارامس_تشيك` | `aiomonitor.webui.utils.APIParams.check` | دالة |
| `يومونيتور_ويبوي_وتيلس_API_بارامس_جلب_تشيكير` | `aiomonitor.webui.utils.APIParams.get_checker` | دالة |
| `يومونيتور_ويبوي_وتيلس_تشيك_بارامس` | `aiomonitor.webui.utils.check_params` | دالة |
| `يومونيتور_يكسيبتيونس_ميسينج_تاسك` | `aiomonitor.exceptions.MissingTask` | دالة |
| `يومونيتور_أنواع_فورمات_عنصر_أنواع_كونتينت` | `aiomonitor.types.FormatItemTypes.CONTENT` | ثابت |
| `يومونيتور_أنواع_فورمات_عنصر_أنواع_هيدير` | `aiomonitor.types.FormatItemTypes.HEADER` | ثابت |
| `يومونيتور_تيرموي_كوماندس_TYPE_تشيكينج` | `aiomonitor.termui.commands.TYPE_CHECKING` | ثابت |
| `يومونيتور_تيرموي_كومبليتيون_TYPE_تشيكينج` | `aiomonitor.termui.completion.TYPE_CHECKING` | ثابت |
| `يومونيتور_كلي_مونيتور_HOST` | `aiomonitor.cli.MONITOR_HOST` | ثابت |
| `يومونيتور_كلي_مونيتور_تيرموي_PORT` | `aiomonitor.cli.MONITOR_TERMUI_PORT` | ثابت |
| `يومونيتور_كونتيكست_TYPE_تشيكينج` | `aiomonitor.context.TYPE_CHECKING` | ثابت |
| `يومونيتور_كونسول_PORT` | `aiomonitor.CONSOLE_PORT` | ثابت |
| `يومونيتور_مونيتور_HOST` | `aiomonitor.MONITOR_HOST` | ثابت |
| `يومونيتور_مونيتور_PORT` | `aiomonitor.MONITOR_PORT` | ثابت |
| `يومونيتور_مونيتور_WEBUI_PORT` | `aiomonitor.MONITOR_WEBUI_PORT` | ثابت |
| `يومونيتور_مونيتور_تيرموي_PORT` | `aiomonitor.MONITOR_TERMUI_PORT` | ثابت |
| `يومونيتور_مونيتور_كونسول_PORT` | `aiomonitor.monitor.CONSOLE_PORT` | ثابت |
| `يومونيتور_مونيتور_مونيتور_HOST` | `aiomonitor.monitor.MONITOR_HOST` | ثابت |
| `يومونيتور_مونيتور_مونيتور_WEBUI_PORT` | `aiomonitor.monitor.MONITOR_WEBUI_PORT` | ثابت |
| `يومونيتور_مونيتور_مونيتور_تيرموي_PORT` | `aiomonitor.monitor.MONITOR_TERMUI_PORT` | ثابت |
| `يومونيتور_ويبوي_اب_TYPE_تشيكينج` | `aiomonitor.webui.app.TYPE_CHECKING` | ثابت |
| `يومونيتور_ويبوي_اب_تاسك_أنواع_تيرميناتيد` | `aiomonitor.webui.app.TaskTypes.TERMINATED` | ثابت |
| `يومونيتور_ويبوي_اب_تاسك_أنواع_رونينج` | `aiomonitor.webui.app.TaskTypes.RUNNING` | ثابت |
