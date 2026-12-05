"""مولّد تلقائياً — مكتبة dockerpty لـ APL.

مكتبة dockerpty للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية dockerpty، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DOCKERPTY_FUNCS = {
    "دوكيربتي_بتي_WINCH_هاندلير": "dockerpty.pty.WINCHHandler",
    "دوكيربتي_بتي_WINCH_هاندلير_إيقاف": "dockerpty.pty.WINCHHandler.stop",
    "دوكيربتي_بتي_WINCH_هاندلير_بدء": "dockerpty.pty.WINCHHandler.start",
    "دوكيربتي_بتي_بسيودو_تيرمينال": "dockerpty.pty.PseudoTerminal",
    "دوكيربتي_بتي_بسيودو_تيرمينال_بدء": "dockerpty.pty.PseudoTerminal.start",
    "دوكيربتي_بتي_بسيودو_تيرمينال_ريسيز": "dockerpty.pty.PseudoTerminal.resize",
    "دوكيربتي_بتي_بسيودو_تيرمينال_سوكيتس": "dockerpty.pty.PseudoTerminal.sockets",
    "دوكيربتي_بتي_شغّل_وبيراتيون": "dockerpty.pty.RunOperation",
    "دوكيربتي_بتي_شغّل_وبيراتيون_بدء": "dockerpty.pty.RunOperation.start",
    "دوكيربتي_بتي_شغّل_وبيراتيون_ريسيز": "dockerpty.pty.RunOperation.resize",
    "دوكيربتي_بتي_شغّل_وبيراتيون_سوكيتس": "dockerpty.pty.RunOperation.sockets",
    "دوكيربتي_بتي_شغّل_وبيراتيون_يسراو": "dockerpty.pty.RunOperation.israw",
    "دوكيربتي_بتي_وبيراتيون": "dockerpty.pty.Operation",
    "دوكيربتي_بتي_وبيراتيون_بدء": "dockerpty.pty.Operation.start",
    "دوكيربتي_بتي_وبيراتيون_ريسيز": "dockerpty.pty.Operation.resize",
    "دوكيربتي_بتي_وبيراتيون_سوكيتس": "dockerpty.pty.Operation.sockets",
    "دوكيربتي_بتي_وبيراتيون_يسراو": "dockerpty.pty.Operation.israw",
    "دوكيربتي_بتي_يكسيك_إنشاء": "dockerpty.pty.exec_create",
    "دوكيربتي_بتي_يكسيك_وبيراتيون": "dockerpty.pty.ExecOperation",
    "دوكيربتي_بتي_يكسيك_وبيراتيون_بدء": "dockerpty.pty.ExecOperation.start",
    "دوكيربتي_بتي_يكسيك_وبيراتيون_ريسيز": "dockerpty.pty.ExecOperation.resize",
    "دوكيربتي_بتي_يكسيك_وبيراتيون_سوكيتس": "dockerpty.pty.ExecOperation.sockets",
    "دوكيربتي_بتي_يكسيك_وبيراتيون_هل_بروسيس_تي": "dockerpty.pty.ExecOperation.is_process_tty",
    "دوكيربتي_بتي_يكسيك_وبيراتيون_يسراو": "dockerpty.pty.ExecOperation.israw",
    "دوكيربتي_بدء": "dockerpty.start",
    "دوكيربتي_بدء_يكسيك": "dockerpty.start_exec",
    "دوكيربتي_تي_تيرمينال": "dockerpty.tty.Terminal",
    "دوكيربتي_تي_تيرمينال_إيقاف": "dockerpty.tty.Terminal.stop",
    "دوكيربتي_تي_تيرمينال_بدء": "dockerpty.tty.Terminal.start",
    "دوكيربتي_تي_تيرمينال_يسراو": "dockerpty.tty.Terminal.israw",
    "دوكيربتي_تي_حجم": "dockerpty.tty.size",
    "دوكيربتي_يكسيك_كوماند": "dockerpty.exec_command",
    "دوكيربتي_يو_بومب": "dockerpty.io.Pump",
    "دوكيربتي_يو_بومب_ضبط_بلوكينج": "dockerpty.io.Pump.set_blocking",
    "دوكيربتي_يو_بومب_فلوش": "dockerpty.io.Pump.flush",
    "دوكيربتي_يو_بومب_فيلينو": "dockerpty.io.Pump.fileno",
    "دوكيربتي_يو_بومب_هل_دون": "dockerpty.io.Pump.is_done",
    "دوكيربتي_يو_تدفق": "dockerpty.io.Stream",
    "دوكيربتي_يو_تدفق_أغلق": "dockerpty.io.Stream.close",
    "دوكيربتي_يو_تدفق_اقرأ": "dockerpty.io.Stream.read",
    "دوكيربتي_يو_تدفق_اكتب": "dockerpty.io.Stream.write",
    "دوكيربتي_يو_تدفق_دو_اكتب": "dockerpty.io.Stream.do_write",
    "دوكيربتي_يو_تدفق_ضبط_بلوكينج": "dockerpty.io.Stream.set_blocking",
    "دوكيربتي_يو_تدفق_فيلينو": "dockerpty.io.Stream.fileno",
    "دوكيربتي_يو_تدفق_نيدس_اكتب": "dockerpty.io.Stream.needs_write",
    "دوكيربتي_يو_ديموكسير": "dockerpty.io.Demuxer",
    "دوكيربتي_يو_ديموكسير_أغلق": "dockerpty.io.Demuxer.close",
    "دوكيربتي_يو_ديموكسير_اقرأ": "dockerpty.io.Demuxer.read",
    "دوكيربتي_يو_ديموكسير_اكتب": "dockerpty.io.Demuxer.write",
    "دوكيربتي_يو_ديموكسير_دو_اكتب": "dockerpty.io.Demuxer.do_write",
    "دوكيربتي_يو_ديموكسير_ضبط_بلوكينج": "dockerpty.io.Demuxer.set_blocking",
    "دوكيربتي_يو_ديموكسير_فيلينو": "dockerpty.io.Demuxer.fileno",
    "دوكيربتي_يو_ديموكسير_نيدس_اكتب": "dockerpty.io.Demuxer.needs_write",
    "دوكيربتي_يو_سيليكت": "dockerpty.io.select",
    "دوكيربتي_يو_ضبط_بلوكينج": "dockerpty.io.set_blocking",
}

DOCKERPTY_CONSTS = {
}

IMPORT_MODULES = ['dockerpty', 'dockerpty.io', 'dockerpty.pty', 'dockerpty.tty']
IMPORT_CHECK = r"(?<![\w.])(?:dockerpty)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DOCKERPTY_HELP = [
    "# dockerpty - مكتبة dockerpty للغة APL",
]

_DOCKERPTY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _dockerpty_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DOCKERPTY_CONSTS:
        return DOCKERPTY_CONSTS[word]
    if word in DOCKERPTY_FUNCS:
        return DOCKERPTY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DOCKERPTY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DOCKERPTY_TOKEN.sub(_dockerpty_replace, text)
