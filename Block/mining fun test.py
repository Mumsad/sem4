import hashlib
import random
import string
import json
import binascii
import numpy as np
import pandas as pd
import pylab as pl
import logging
import datetime
importcollection
import Crypto
import Crypto.random
from crypto.Hash import SHA
from Crypto.PublicKey import RSA
from Crypto.Signature import PKCS1_v1_5

def sha256(message):
    return hashlib.sha256(message.encode('ascii')).hexdigest()
def mine(message, difficulty=1):

    assert difficulty >=1
    prefix ='i' * difficulty

    for i in range(1000):
        digest = sha256(str(hash(message))+ str(i))
        if digest.startswidth(prefix):
            print("after"+str(i)+" iterations found nonce: " + digest)
            return digest

        return None

    mine("test message", 2 )
                  














                              
                        
