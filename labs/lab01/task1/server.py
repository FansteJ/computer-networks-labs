import socket

s = socket.socket() # TCP nad IPv4 po default-u
s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
s.bind(('0.0.0.0', 2026))
s.listen(1)

c, addr = s.accept()
print('Povezao se klijent', addr)
print('Gasimo sve konekcije...')
c.close()
s.close()