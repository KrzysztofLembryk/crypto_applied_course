import random
import hashlib
from lightecc import LightECC
# https://sefiks.com/2018/02/16/elegant-signatures-with-elliptic-curve-cryptography/

def sign(hash, priv_key, rand_key, rand_point, order):
    r = rand_point.x % order
 
    s = hash + (r * priv_key)
    s = s * pow(rand_key, -1, order)
    s = s % order

    return s

if __name__ == "__main__":
    curve = LightECC(
        form_name="weierstrass", # or edwards, koblitz
        curve_name="secp256k1", # bitcoin curve
    )

    # base point
    G = curve.G
    # order of the elliptic curve
    order = curve.n

    msg1 = b"first message"
    msg2 = b"second message"

    priv_key = random.getrandbits(256)
    public_key = priv_key * G

    rand_key = random.getrandbits(128)
    rand_point = rand_key * G

    hashHex1 = hashlib.sha1(msg1).hexdigest()
    h1 = int(hashHex1, 16)

    hashHex2 = hashlib.sha1(msg2).hexdigest()
    h2 = int(hashHex2, 16)

    s1 = sign(
        hash=h1,
        priv_key=priv_key,
        rand_key=rand_key,
        rand_point=rand_point,
        order=order
    )

    s2 = sign(
        hash=h2,
        priv_key=priv_key,
        rand_key=rand_key,
        rand_point=rand_point,
        order=order
    )

    # h1 - h2: hash values of 1st and 2nd message
    # s1 - s2: s parts of the 1st and 2nd signature
 
    randomKeyPrime = ( ( (h1 - h2) % order ) * pow(s1 - s2, -1, order) ) % order
    assert rand_key == randomKeyPrime
    
    randomPointPrime = randomKeyPrime * G
    rPrime = randomPointPrime.x
    assert rPrime == rand_point.x
    
    privateKeyPrime = ( (s1 * randomKeyPrime - h1) * pow(rPrime, -1, order) ) % order
    assert privateKeyPrime == priv_key


    print(f"rand_key: {rand_key}\n retrieved_rand_key {randomKeyPrime}")
    print(f"rand_point: {rand_point.x}\n retrieved_rand_point {rPrime}")
    print(f"private_key: {priv_key}\n retrieved_priv_key {privateKeyPrime}")
