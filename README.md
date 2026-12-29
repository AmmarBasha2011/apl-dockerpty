Last updated: 2026-12-05

# مكتبة dockerpty للغة APL

مكتبة dockerpty للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `dockerpty`.

## التثبيت

```
عمار مكتبة تحميل dockerpty
```

أو من داخل مشروعك:

```apl
استورد dockerpty
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `dockerpty`، فلازم تكون متسطبة:

```
pip install dockerpty
```

## الكلمات اللي بتضيفها

**55 عنصراً عربياً** (الدوال: 55، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `دوكيربتي_بتي_WINCH_هاندلير` | `dockerpty.pty.WINCHHandler` | دالة |
| `دوكيربتي_بتي_WINCH_هاندلير_إيقاف` | `dockerpty.pty.WINCHHandler.stop` | دالة |
| `دوكيربتي_بتي_WINCH_هاندلير_بدء` | `dockerpty.pty.WINCHHandler.start` | دالة |
| `دوكيربتي_بتي_بسيودو_تيرمينال` | `dockerpty.pty.PseudoTerminal` | دالة |
| `دوكيربتي_بتي_بسيودو_تيرمينال_بدء` | `dockerpty.pty.PseudoTerminal.start` | دالة |
| `دوكيربتي_بتي_بسيودو_تيرمينال_ريسيز` | `dockerpty.pty.PseudoTerminal.resize` | دالة |
| `دوكيربتي_بتي_بسيودو_تيرمينال_سوكيتس` | `dockerpty.pty.PseudoTerminal.sockets` | دالة |
| `دوكيربتي_بتي_شغّل_وبيراتيون` | `dockerpty.pty.RunOperation` | دالة |
| `دوكيربتي_بتي_شغّل_وبيراتيون_بدء` | `dockerpty.pty.RunOperation.start` | دالة |
| `دوكيربتي_بتي_شغّل_وبيراتيون_ريسيز` | `dockerpty.pty.RunOperation.resize` | دالة |
| `دوكيربتي_بتي_شغّل_وبيراتيون_سوكيتس` | `dockerpty.pty.RunOperation.sockets` | دالة |
| `دوكيربتي_بتي_شغّل_وبيراتيون_يسراو` | `dockerpty.pty.RunOperation.israw` | دالة |
| `دوكيربتي_بتي_وبيراتيون` | `dockerpty.pty.Operation` | دالة |
| `دوكيربتي_بتي_وبيراتيون_بدء` | `dockerpty.pty.Operation.start` | دالة |
| `دوكيربتي_بتي_وبيراتيون_ريسيز` | `dockerpty.pty.Operation.resize` | دالة |
| `دوكيربتي_بتي_وبيراتيون_سوكيتس` | `dockerpty.pty.Operation.sockets` | دالة |
| `دوكيربتي_بتي_وبيراتيون_يسراو` | `dockerpty.pty.Operation.israw` | دالة |
| `دوكيربتي_بتي_يكسيك_إنشاء` | `dockerpty.pty.exec_create` | دالة |
| `دوكيربتي_بتي_يكسيك_وبيراتيون` | `dockerpty.pty.ExecOperation` | دالة |
| `دوكيربتي_بتي_يكسيك_وبيراتيون_بدء` | `dockerpty.pty.ExecOperation.start` | دالة |
| `دوكيربتي_بتي_يكسيك_وبيراتيون_ريسيز` | `dockerpty.pty.ExecOperation.resize` | دالة |
| `دوكيربتي_بتي_يكسيك_وبيراتيون_سوكيتس` | `dockerpty.pty.ExecOperation.sockets` | دالة |
| `دوكيربتي_بتي_يكسيك_وبيراتيون_هل_بروسيس_تي` | `dockerpty.pty.ExecOperation.is_process_tty` | دالة |
| `دوكيربتي_بتي_يكسيك_وبيراتيون_يسراو` | `dockerpty.pty.ExecOperation.israw` | دالة |
| `دوكيربتي_بدء` | `dockerpty.start` | دالة |
| `دوكيربتي_بدء_يكسيك` | `dockerpty.start_exec` | دالة |
| `دوكيربتي_تي_تيرمينال` | `dockerpty.tty.Terminal` | دالة |
| `دوكيربتي_تي_تيرمينال_إيقاف` | `dockerpty.tty.Terminal.stop` | دالة |
| `دوكيربتي_تي_تيرمينال_بدء` | `dockerpty.tty.Terminal.start` | دالة |
| `دوكيربتي_تي_تيرمينال_يسراو` | `dockerpty.tty.Terminal.israw` | دالة |
| `دوكيربتي_تي_حجم` | `dockerpty.tty.size` | دالة |
| `دوكيربتي_يكسيك_كوماند` | `dockerpty.exec_command` | دالة |
| `دوكيربتي_يو_بومب` | `dockerpty.io.Pump` | دالة |
| `دوكيربتي_يو_بومب_ضبط_بلوكينج` | `dockerpty.io.Pump.set_blocking` | دالة |
| `دوكيربتي_يو_بومب_فلوش` | `dockerpty.io.Pump.flush` | دالة |
| `دوكيربتي_يو_بومب_فيلينو` | `dockerpty.io.Pump.fileno` | دالة |
| `دوكيربتي_يو_بومب_هل_دون` | `dockerpty.io.Pump.is_done` | دالة |
| `دوكيربتي_يو_تدفق` | `dockerpty.io.Stream` | دالة |
| `دوكيربتي_يو_تدفق_أغلق` | `dockerpty.io.Stream.close` | دالة |
| `دوكيربتي_يو_تدفق_اقرأ` | `dockerpty.io.Stream.read` | دالة |
| `دوكيربتي_يو_تدفق_اكتب` | `dockerpty.io.Stream.write` | دالة |
| `دوكيربتي_يو_تدفق_دو_اكتب` | `dockerpty.io.Stream.do_write` | دالة |
| `دوكيربتي_يو_تدفق_ضبط_بلوكينج` | `dockerpty.io.Stream.set_blocking` | دالة |
| `دوكيربتي_يو_تدفق_فيلينو` | `dockerpty.io.Stream.fileno` | دالة |
| `دوكيربتي_يو_تدفق_نيدس_اكتب` | `dockerpty.io.Stream.needs_write` | دالة |
| `دوكيربتي_يو_ديموكسير` | `dockerpty.io.Demuxer` | دالة |
| `دوكيربتي_يو_ديموكسير_أغلق` | `dockerpty.io.Demuxer.close` | دالة |
| `دوكيربتي_يو_ديموكسير_اقرأ` | `dockerpty.io.Demuxer.read` | دالة |
| `دوكيربتي_يو_ديموكسير_اكتب` | `dockerpty.io.Demuxer.write` | دالة |
| `دوكيربتي_يو_ديموكسير_دو_اكتب` | `dockerpty.io.Demuxer.do_write` | دالة |
| `دوكيربتي_يو_ديموكسير_ضبط_بلوكينج` | `dockerpty.io.Demuxer.set_blocking` | دالة |
| `دوكيربتي_يو_ديموكسير_فيلينو` | `dockerpty.io.Demuxer.fileno` | دالة |
| `دوكيربتي_يو_ديموكسير_نيدس_اكتب` | `dockerpty.io.Demuxer.needs_write` | دالة |
| `دوكيربتي_يو_سيليكت` | `dockerpty.io.select` | دالة |
| `دوكيربتي_يو_ضبط_بلوكينج` | `dockerpty.io.set_blocking` | دالة |
