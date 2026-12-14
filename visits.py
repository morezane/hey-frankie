#!/usr/bin/python
# Contador de visitantes para Hey Frankie! (PirateBox / lighttpd cgi-bin)
# Compatible con Python 2.7 y 3.x. Incrementa un contador en cada visita
# y devuelve el total en texto plano.
import os
import sys

try:
    import fcntl
except ImportError:
    fcntl = None


def open_counter():
    base = os.path.dirname(os.path.abspath(__file__))
    candidates = (
        '/opt/piratebox/share/visits.count',   # persistente (USB)
        os.path.join(base, 'visits.count'),
        '/tmp/visits.count',
        '/dev/shm/visits.count',
    )
    for path in candidates:
        try:
            fd = os.open(path, os.O_RDWR | os.O_CREAT, 0o666)
            return fd
        except OSError:
            continue
    return None


def main():
    n = 0
    fd = open_counter()
    if fd is not None:
        if fcntl:
            fcntl.flock(fd, fcntl.LOCK_EX)
        try:
            data = os.read(fd, 32).strip()
            try:
                n = int(data or b'0')
            except ValueError:
                n = 0
            n += 1
            os.lseek(fd, 0, os.SEEK_SET)
            os.ftruncate(fd, 0)
            os.write(fd, str(n).encode())
        finally:
            if fcntl:
                fcntl.flock(fd, fcntl.LOCK_UN)
            os.close(fd)

    sys.stdout.write('Content-Type: text/plain; charset=utf-8\r\n')
    sys.stdout.write('Cache-Control: no-store, no-cache, must-revalidate\r\n')
    sys.stdout.write('\r\n')
    sys.stdout.write(str(n))
    sys.stdout.write('\n')


if __name__ == '__main__':
    main()
