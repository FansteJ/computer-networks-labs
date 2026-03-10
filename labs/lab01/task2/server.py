import socket

s = socket.socket() # TCP nad IPv4 po default-u
s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
s.bind(('0.0.0.0', 2026))
s.listen(100)

while True:
    try:
        c, addr = s.accept()
        print('Povezao se klijent', addr)

        c.sendall('Dobrodosli na server'.encode())
        data = c.recv(1024)
        poruka = data.decode()
        print('Poruka klijenta', poruka)

        c.sendall(f'Primio sam [{poruka}]'.encode())
        # Moze se razdvojiti u vise poruka:
        # txt = 'Primio sam [' + poruka + ']'
        # data = txt.encode()
        # c.sendall(data)
    
    except (OSError, socket.error) as e:
        print('Greska', e)
    except Exception as e:
        print('Neocekivana greska', e)
    finally:
        print('Gasimo konekciju ka klijentu')
        c.close()
        if poruka == 'kraj':
            break

print('Gasimo server...')
s.close()