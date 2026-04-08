from ec_data import p, a, q, P
import gostcrypto
from ec import multiply, add_up
import random

def sig_making(message_file, d):
    with open (message_file, 'rb') as mess:
        message = mess.read()   

    if 2**254 < q < 2**256:
        h = list((gostcrypto.gosthash.new('streebog256', data = message)).digest())

    if 2**508 < q < 2**512:
        h = list((gostcrypto.gosthash.new('streebog512', data = message)).digest())
    
    h_vec = ''
    for byte in h:
        h_vec += bin(byte)[2:].zfill(8)

    alfa = int(str(h_vec), 2)     
    e = alfa % q 
    if e == int(0):
        e = int(1)

    s = 0
    r = 0
    while s == 0 or r == 0:
        k = random.randint(1, q-1)
        C = multiply(P, k, a, p)
        r = C[0] % q 
        s = (r*d + k*e) % q

    if 2**254 < q < 2**256:
        r_vec = str(bin(r)[2:].zfill(256))
        s_vec = str(bin(s)[2:].zfill(256))
        sign = r_vec + s_vec

    if 2**508 < q < 2**512:
        r_vec = str(bin(r)[2:].zfill(512))
        s_vec = str(bin(s)[2:].zfill(512))
        sign = r_vec + s_vec

    signature_bytes = []
    for i in range(0, len(sign), 8):
        string = sign[i:(i+8)]
        signature_bytes.append(int(string, 2))

    with open('sig.png','wb') as file_write:
            file_write.write(bytes(signature_bytes))

    Q = multiply(P, d, a, p)

    print(f'Ключ проверки подписи: {Q}')        

    print("ЭЦП успешно сформирована!")


def sig_checking(sig_file, message_file, Q):
    with open (sig_file, 'rb') as sig:
        sig_bytes = list(sig.read())

    sig_bits_str = ''
    for byte in sig_bytes:
        sig_bits_str += bin(byte)[2:].zfill(8)

    half_point = len(sig_bits_str)//2 
    r = int(sig_bits_str[:half_point], 2)
    s = int(sig_bits_str[half_point:], 2)  

    if 0 < r < q and 0 < s < q:
        pass
    else:
        print('ПОДПИСЬ НЕВЕРНА!')

    with open (message_file, 'rb') as mess:
        message = mess.read()

    if 2**254 < q < 2**256:
        h = list((gostcrypto.gosthash.new('streebog256', data = message)).digest())

    if 2**508 < q < 2**512:
        h = list((gostcrypto.gosthash.new('streebog512', data = message)).digest())
    
    h_vec = ''
    for byte in h:
        h_vec += bin(byte)[2:].zfill(8)

    alfa = int(str(h_vec), 2)     
    e = alfa % q 
    if e == int(0):
        e = int(1)  

    v = pow(e, -1, q)
    z1 = (s*v) % q
    z2 = (-r*v) % q

    C1 = multiply(P, z1, a, p)
    C2 = multiply(Q, z2, a, p)
    C = add_up(C1, C2, a, p)
    R = C[0] % q

    if r == R:
        print("ПОДПИСЬ ВЕРНА!") 
    else:
        print('ПОДПИСЬ НЕВЕРНА!')    











           


        


    
