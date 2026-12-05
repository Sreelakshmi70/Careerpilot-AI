import quopri
from django.core.mail.backends.console import EmailBackend as ConsoleEmailBackend


class CleanConsoleEmailBackend(ConsoleEmailBackend):
    """
    Console email backend that decodes quoted-printable MIME encoding so
    long URLs (such as password reset links) print on a single unbroken line.
    """

    def write_message(self, message):
        raw = message.message().as_bytes()
        decoded = quopri.decodestring(raw).decode('utf-8', errors='replace')
        self.stream.write(decoded)
        self.stream.write('\n' + ('-' * 79) + '\n')
