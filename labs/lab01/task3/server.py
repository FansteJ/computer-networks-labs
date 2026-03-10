import socket

def primi_poruku(s: socket.socket) -> str:
    txt = s.recv(1024).decode()
    print(f'Klijent {s.getpeername()} > {txt}')
    return txt

def posalji_poruku(s: socket.socket, txt: str):
    s.sendall(txt.encode())

s = socket.socket() # TCP nad IPv4 po default-u
s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
s.bind(('0.0.0.0', 2026))
s.listen(100)

def chat(client_socket: socket.socket):
    poruka = ''
    while True:
        poruka = primi_poruku(client_socket)
        if poruka in ['kraj', 'kraj!']:
            break
        posalji_poruku(client_socket, input('Moja poruka > '))
        
    return poruka

while True:
    poruka = ''
    try:
        c, addr = s.accept()
        print('Klijent se povezao', addr)
        poruka = chat(c)
    except (OSError, socket.error) as e:
        print('Greska', e)
    except Exception as e:
        print('Neocekivana greska', e)
    finally:
        print('Gasimo konekciju ka klijentu')
        c.close()
        if poruka == 'kraj!':
            break

print('Gasimo server...')
s.close()