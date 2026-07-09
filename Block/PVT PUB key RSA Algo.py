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
import collections

import Crypto
import Crypto.Random
from Crypto.Hash import SHA
from Crypto.PunlicKey import RSA
from Crypto.Signature import PKCS1_v1_5

class Client:
    def __init__(self):
        random= Crypto.Random.new().read

        self._privatekey = self._private_key.publickey()
        self._signer = PKCS1_v1_5.new(self._private_key)

def indentify(self):
    return binascii.hexlify(self.public_key.exportkey(fromat='DER')).decode('ascii')

    Sufiyan = Client()
    print(Sufiyan.identity)
