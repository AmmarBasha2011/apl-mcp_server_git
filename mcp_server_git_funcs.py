"""مولّد تلقائياً — مكتبة mcp_server_git لـ APL.

مكتبة mcp_server_git للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mcp_server_git، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MCP_SERVER_GIT_FUNCS = {
    "مكب_سيرفير_جيت_ترانسبورت_شغّل": "mcp_server_git.transport.run",
    "مكب_سيرفير_جيت_ترانسبورت_لوكالهوست_وريجين_ميدليوار": "mcp_server_git.transport.LocalhostOriginMiddleware",
    "مكب_سيرفير_جيت_ترانسبورت_هتب_يندبوينت": "mcp_server_git.transport.http_endpoint",
    "مكب_سيرفير_جيت_ترانسبورت_وريجين_الويد": "mcp_server_git.transport.origin_allowed",
    "مكب_سيرفير_جيت_سيرفير_إنشاء_سيرفير": "mcp_server_git.server.create_server",
    "مكب_سيرفير_جيت_سيرفير_جيت_أضف": "mcp_server_git.server.git_add",
    "مكب_سيرفير_جيت_سيرفير_جيت_إنشاء_برانتش": "mcp_server_git.server.git_create_branch",
    "مكب_سيرفير_جيت_سيرفير_جيت_برانتش": "mcp_server_git.server.git_branch",
    "مكب_سيرفير_جيت_سيرفير_جيت_برومبتس": "mcp_server_git.server.GitPrompts",
    "مكب_سيرفير_جيت_سيرفير_جيت_تشيكاوت": "mcp_server_git.server.git_checkout",
    "مكب_سيرفير_جيت_سيرفير_جيت_تولس": "mcp_server_git.server.GitTools",
    "مكب_سيرفير_جيت_سيرفير_جيت_ديف": "mcp_server_git.server.git_diff",
    "مكب_سيرفير_جيت_سيرفير_جيت_ديف_ستاجيد": "mcp_server_git.server.git_diff_staged",
    "مكب_سيرفير_جيت_سيرفير_جيت_ديف_ونستاجيد": "mcp_server_git.server.git_diff_unstaged",
    "مكب_سيرفير_جيت_سيرفير_جيت_ريسيت": "mcp_server_git.server.git_reset",
    "مكب_سيرفير_جيت_سيرفير_جيت_ريموت": "mcp_server_git.server.git_remote",
    "مكب_سيرفير_جيت_سيرفير_جيت_ستاتوس": "mcp_server_git.server.git_status",
    "مكب_سيرفير_جيت_سيرفير_جيت_سجل": "mcp_server_git.server.git_log",
    "مكب_سيرفير_جيت_سيرفير_جيت_شو": "mcp_server_git.server.git_show",
    "مكب_سيرفير_جيت_سيرفير_جيت_كوميت": "mcp_server_git.server.git_commit",
    "مكب_سيرفير_جيت_سيرفير_جيت_ميرج": "mcp_server_git.server.git_merge",
    "مكب_سيرفير_جيت_سيرفير_ريبورتس_فيلوريس": "mcp_server_git.server.reports_failures",
    "مكب_سيرفير_جيت_سيرفير_ريبورتيد_إلى_موديل": "mcp_server_git.server.reported_to_model",
    "مكب_سيرفير_جيت_سيرفير_ريبورتيد_اس_ينفاليد_بارامس": "mcp_server_git.server.reported_as_invalid_params",
    "مكب_سيرفير_جيت_سيرفير_ريداكت_ورل": "mcp_server_git.server.redact_url",
    "مكب_سيرفير_جيت_سيرفير_ريكورد_روت_جيت_ديرس": "mcp_server_git.server.record_root_git_dirs",
    "مكب_سيرفير_جيت_سيرفير_سوماريز_تشانجيس_برومبت": "mcp_server_git.server.summarize_changes_prompt",
    "مكب_سيرفير_جيت_سيرفير_سيرف": "mcp_server_git.server.serve",
    "مكب_سيرفير_جيت_سيرفير_علم_ينجيكتيون_خطأ": "mcp_server_git.server.FlagInjectionError",
    "مكب_سيرفير_جيت_سيرفير_فاليدات_ريبو_مسار": "mcp_server_git.server.validate_repo_path",
    "مكب_سيرفير_جيت_سيرفير_فاليدات_وبينيد_ريبو": "mcp_server_git.server.validate_opened_repo",
    "مكب_سيرفير_جيت_سيرفير_كوميت_ميساج_برومبت": "mcp_server_git.server.commit_message_prompt",
    "مكب_سيرفير_جيت_سيرفير_هاردين_ريبو": "mcp_server_git.server.harden_repo",
    "مكب_سيرفير_جيت_سيرفير_وريتيس": "mcp_server_git.server.writes",
    "مكب_سيرفير_جيت_سيرفير_وريتيس_وبجيكتس": "mcp_server_git.server.writes_objects",
}

MCP_SERVER_GIT_CONSTS = {
    "مكب_سيرفير_جيت_ترانسبورت_افتراضي_HOST": "mcp_server_git.transport.DEFAULT_HOST",
    "مكب_سيرفير_جيت_ترانسبورت_افتراضي_PORT": "mcp_server_git.transport.DEFAULT_PORT",
    "مكب_سيرفير_جيت_سيرفير_افتراضي_كونتيكست_LINES": "mcp_server_git.server.DEFAULT_CONTEXT_LINES",
    "مكب_سيرفير_جيت_سيرفير_تيميستامب_فورماتس": "mcp_server_git.server.TIMESTAMP_FORMATS",
    "مكب_سيرفير_جيت_سيرفير_جيت_برومبتس_سوماريز_تشانجيس": "mcp_server_git.server.GitPrompts.SUMMARIZE_CHANGES",
    "مكب_سيرفير_جيت_سيرفير_جيت_برومبتس_كوميت_ميساج": "mcp_server_git.server.GitPrompts.COMMIT_MESSAGE",
    "مكب_سيرفير_جيت_سيرفير_جيت_تولس_ADD": "mcp_server_git.server.GitTools.ADD",
    "مكب_سيرفير_جيت_سيرفير_جيت_تولس_DIFF": "mcp_server_git.server.GitTools.DIFF",
    "مكب_سيرفير_جيت_سيرفير_جيت_تولس_DIFF_ستاجيد": "mcp_server_git.server.GitTools.DIFF_STAGED",
    "مكب_سيرفير_جيت_سيرفير_جيت_تولس_DIFF_ونستاجيد": "mcp_server_git.server.GitTools.DIFF_UNSTAGED",
    "مكب_سيرفير_جيت_سيرفير_جيت_تولس_LOG": "mcp_server_git.server.GitTools.LOG",
    "مكب_سيرفير_جيت_سيرفير_جيت_تولس_MERGE": "mcp_server_git.server.GitTools.MERGE",
    "مكب_سيرفير_جيت_سيرفير_جيت_تولس_RESET": "mcp_server_git.server.GitTools.RESET",
    "مكب_سيرفير_جيت_سيرفير_جيت_تولس_SHOW": "mcp_server_git.server.GitTools.SHOW",
    "مكب_سيرفير_جيت_سيرفير_جيت_تولس_إنشاء_برانتش": "mcp_server_git.server.GitTools.CREATE_BRANCH",
    "مكب_سيرفير_جيت_سيرفير_جيت_تولس_برانتش": "mcp_server_git.server.GitTools.BRANCH",
    "مكب_سيرفير_جيت_سيرفير_جيت_تولس_تشيكاوت": "mcp_server_git.server.GitTools.CHECKOUT",
    "مكب_سيرفير_جيت_سيرفير_جيت_تولس_ريموت": "mcp_server_git.server.GitTools.REMOTE",
    "مكب_سيرفير_جيت_سيرفير_جيت_تولس_ستاتوس": "mcp_server_git.server.GitTools.STATUS",
    "مكب_سيرفير_جيت_سيرفير_جيت_تولس_كوميت": "mcp_server_git.server.GitTools.COMMIT",
    "مكب_سيرفير_جيت_سيرفير_ريداكتيد": "mcp_server_git.server.REDACTED",
    "مكب_سيرفير_جيت_سيرفير_سيرفير_فيرسيون": "mcp_server_git.server.SERVER_VERSION",
    "مكب_سيرفير_جيت_سيرفير_ينفاليد_بارامس": "mcp_server_git.server.INVALID_PARAMS",
}

IMPORT_MODULES = ['mcp_server_git', 'mcp_server_git.server', 'mcp_server_git.transport']
IMPORT_CHECK = r"(?<![\w.])(?:mcp_server_git)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MCP_SERVER_GIT_HELP = [
    "# mcp_server_git - مكتبة mcp_server_git للغة APL",
]

_MCP_SERVER_GIT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mcp_server_git_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MCP_SERVER_GIT_CONSTS:
        return MCP_SERVER_GIT_CONSTS[word]
    if word in MCP_SERVER_GIT_FUNCS:
        return MCP_SERVER_GIT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MCP_SERVER_GIT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MCP_SERVER_GIT_TOKEN.sub(_mcp_server_git_replace, text)
