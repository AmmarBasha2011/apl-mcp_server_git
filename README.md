# مكتبة mcp_server_git للغة APL

مكتبة mcp_server_git للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `mcp_server_git`.

## التثبيت

```
عمار مكتبة تحميل mcp_server_git
```

أو من داخل مشروعك:

```apl
استورد mcp_server_git
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `mcp_server_git`، فلازم تكون متسطبة:

```
pip install mcp-server-git
```

## الكلمات اللي بتضيفها

**58 عنصراً عربياً** (الدوال: 35، الثوابت: 23).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `مكب_سيرفير_جيت_ترانسبورت_شغّل` | `mcp_server_git.transport.run` | دالة |
| `مكب_سيرفير_جيت_ترانسبورت_لوكالهوست_وريجين_ميدليوار` | `mcp_server_git.transport.LocalhostOriginMiddleware` | دالة |
| `مكب_سيرفير_جيت_ترانسبورت_هتب_يندبوينت` | `mcp_server_git.transport.http_endpoint` | دالة |
| `مكب_سيرفير_جيت_ترانسبورت_وريجين_الويد` | `mcp_server_git.transport.origin_allowed` | دالة |
| `مكب_سيرفير_جيت_سيرفير_إنشاء_سيرفير` | `mcp_server_git.server.create_server` | دالة |
| `مكب_سيرفير_جيت_سيرفير_جيت_أضف` | `mcp_server_git.server.git_add` | دالة |
| `مكب_سيرفير_جيت_سيرفير_جيت_إنشاء_برانتش` | `mcp_server_git.server.git_create_branch` | دالة |
| `مكب_سيرفير_جيت_سيرفير_جيت_برانتش` | `mcp_server_git.server.git_branch` | دالة |
| `مكب_سيرفير_جيت_سيرفير_جيت_برومبتس` | `mcp_server_git.server.GitPrompts` | دالة |
| `مكب_سيرفير_جيت_سيرفير_جيت_تشيكاوت` | `mcp_server_git.server.git_checkout` | دالة |
| `مكب_سيرفير_جيت_سيرفير_جيت_تولس` | `mcp_server_git.server.GitTools` | دالة |
| `مكب_سيرفير_جيت_سيرفير_جيت_ديف` | `mcp_server_git.server.git_diff` | دالة |
| `مكب_سيرفير_جيت_سيرفير_جيت_ديف_ستاجيد` | `mcp_server_git.server.git_diff_staged` | دالة |
| `مكب_سيرفير_جيت_سيرفير_جيت_ديف_ونستاجيد` | `mcp_server_git.server.git_diff_unstaged` | دالة |
| `مكب_سيرفير_جيت_سيرفير_جيت_ريسيت` | `mcp_server_git.server.git_reset` | دالة |
| `مكب_سيرفير_جيت_سيرفير_جيت_ريموت` | `mcp_server_git.server.git_remote` | دالة |
| `مكب_سيرفير_جيت_سيرفير_جيت_ستاتوس` | `mcp_server_git.server.git_status` | دالة |
| `مكب_سيرفير_جيت_سيرفير_جيت_سجل` | `mcp_server_git.server.git_log` | دالة |
| `مكب_سيرفير_جيت_سيرفير_جيت_شو` | `mcp_server_git.server.git_show` | دالة |
| `مكب_سيرفير_جيت_سيرفير_جيت_كوميت` | `mcp_server_git.server.git_commit` | دالة |
| `مكب_سيرفير_جيت_سيرفير_جيت_ميرج` | `mcp_server_git.server.git_merge` | دالة |
| `مكب_سيرفير_جيت_سيرفير_ريبورتس_فيلوريس` | `mcp_server_git.server.reports_failures` | دالة |
| `مكب_سيرفير_جيت_سيرفير_ريبورتيد_إلى_موديل` | `mcp_server_git.server.reported_to_model` | دالة |
| `مكب_سيرفير_جيت_سيرفير_ريبورتيد_اس_ينفاليد_بارامس` | `mcp_server_git.server.reported_as_invalid_params` | دالة |
| `مكب_سيرفير_جيت_سيرفير_ريداكت_ورل` | `mcp_server_git.server.redact_url` | دالة |
| `مكب_سيرفير_جيت_سيرفير_ريكورد_روت_جيت_ديرس` | `mcp_server_git.server.record_root_git_dirs` | دالة |
| `مكب_سيرفير_جيت_سيرفير_سوماريز_تشانجيس_برومبت` | `mcp_server_git.server.summarize_changes_prompt` | دالة |
| `مكب_سيرفير_جيت_سيرفير_سيرف` | `mcp_server_git.server.serve` | دالة |
| `مكب_سيرفير_جيت_سيرفير_علم_ينجيكتيون_خطأ` | `mcp_server_git.server.FlagInjectionError` | دالة |
| `مكب_سيرفير_جيت_سيرفير_فاليدات_ريبو_مسار` | `mcp_server_git.server.validate_repo_path` | دالة |
| `مكب_سيرفير_جيت_سيرفير_فاليدات_وبينيد_ريبو` | `mcp_server_git.server.validate_opened_repo` | دالة |
| `مكب_سيرفير_جيت_سيرفير_كوميت_ميساج_برومبت` | `mcp_server_git.server.commit_message_prompt` | دالة |
| `مكب_سيرفير_جيت_سيرفير_هاردين_ريبو` | `mcp_server_git.server.harden_repo` | دالة |
| `مكب_سيرفير_جيت_سيرفير_وريتيس` | `mcp_server_git.server.writes` | دالة |
| `مكب_سيرفير_جيت_سيرفير_وريتيس_وبجيكتس` | `mcp_server_git.server.writes_objects` | دالة |
| `مكب_سيرفير_جيت_ترانسبورت_افتراضي_HOST` | `mcp_server_git.transport.DEFAULT_HOST` | ثابت |
| `مكب_سيرفير_جيت_ترانسبورت_افتراضي_PORT` | `mcp_server_git.transport.DEFAULT_PORT` | ثابت |
| `مكب_سيرفير_جيت_سيرفير_افتراضي_كونتيكست_LINES` | `mcp_server_git.server.DEFAULT_CONTEXT_LINES` | ثابت |
| `مكب_سيرفير_جيت_سيرفير_تيميستامب_فورماتس` | `mcp_server_git.server.TIMESTAMP_FORMATS` | ثابت |
| `مكب_سيرفير_جيت_سيرفير_جيت_برومبتس_سوماريز_تشانجيس` | `mcp_server_git.server.GitPrompts.SUMMARIZE_CHANGES` | ثابت |
| `مكب_سيرفير_جيت_سيرفير_جيت_برومبتس_كوميت_ميساج` | `mcp_server_git.server.GitPrompts.COMMIT_MESSAGE` | ثابت |
| `مكب_سيرفير_جيت_سيرفير_جيت_تولس_ADD` | `mcp_server_git.server.GitTools.ADD` | ثابت |
| `مكب_سيرفير_جيت_سيرفير_جيت_تولس_DIFF` | `mcp_server_git.server.GitTools.DIFF` | ثابت |
| `مكب_سيرفير_جيت_سيرفير_جيت_تولس_DIFF_ستاجيد` | `mcp_server_git.server.GitTools.DIFF_STAGED` | ثابت |
| `مكب_سيرفير_جيت_سيرفير_جيت_تولس_DIFF_ونستاجيد` | `mcp_server_git.server.GitTools.DIFF_UNSTAGED` | ثابت |
| `مكب_سيرفير_جيت_سيرفير_جيت_تولس_LOG` | `mcp_server_git.server.GitTools.LOG` | ثابت |
| `مكب_سيرفير_جيت_سيرفير_جيت_تولس_MERGE` | `mcp_server_git.server.GitTools.MERGE` | ثابت |
| `مكب_سيرفير_جيت_سيرفير_جيت_تولس_RESET` | `mcp_server_git.server.GitTools.RESET` | ثابت |
| `مكب_سيرفير_جيت_سيرفير_جيت_تولس_SHOW` | `mcp_server_git.server.GitTools.SHOW` | ثابت |
| `مكب_سيرفير_جيت_سيرفير_جيت_تولس_إنشاء_برانتش` | `mcp_server_git.server.GitTools.CREATE_BRANCH` | ثابت |
| `مكب_سيرفير_جيت_سيرفير_جيت_تولس_برانتش` | `mcp_server_git.server.GitTools.BRANCH` | ثابت |
| `مكب_سيرفير_جيت_سيرفير_جيت_تولس_تشيكاوت` | `mcp_server_git.server.GitTools.CHECKOUT` | ثابت |
| `مكب_سيرفير_جيت_سيرفير_جيت_تولس_ريموت` | `mcp_server_git.server.GitTools.REMOTE` | ثابت |
| `مكب_سيرفير_جيت_سيرفير_جيت_تولس_ستاتوس` | `mcp_server_git.server.GitTools.STATUS` | ثابت |
| `مكب_سيرفير_جيت_سيرفير_جيت_تولس_كوميت` | `mcp_server_git.server.GitTools.COMMIT` | ثابت |
| `مكب_سيرفير_جيت_سيرفير_ريداكتيد` | `mcp_server_git.server.REDACTED` | ثابت |
| `مكب_سيرفير_جيت_سيرفير_سيرفير_فيرسيون` | `mcp_server_git.server.SERVER_VERSION` | ثابت |
| `مكب_سيرفير_جيت_سيرفير_ينفاليد_بارامس` | `mcp_server_git.server.INVALID_PARAMS` | ثابت |
