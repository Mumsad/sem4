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

# Import cryptographic libraries required for Public Key Infrastructure (PKI)
import Crypto
import Crypto.Random
from Crypto.Hash import SHA256   # FIXED: SHA → SHA256 (valid in PyCryptodome)
from Crypto.PublicKey import RSA
from Crypto.Signature import PKCS1_v1_5


# Define the Client class
class Client:
    def _init_(self):
        # Generate a cryptographically secure random number
        random_gen = Crypto.Random.new().read

        # Generate private key using RSA
        self._private_key = RSA.generate(1024, random_gen)

        # Derive public key from private key
        self._public_key = self._private_key.publickey()

        # Create signer object
        self._signer = PKCS1_v1_5.new(self._private_key)

    # Property to get client identity
    @property
    def identity(self):
        return binascii.hexlify(
            self._public_key.exportKey(format='DER')
        ).decode('ascii')


# Define the Transaction class
class Transaction:
    def _init_(self, sender, recipient, value):
        self.sender = sender
        self.recipient = recipient
        self.value = value
        self.time = datetime.datetime.now()

    # Convert transaction to ordered dictionary
    def to_dict(self):
        if self.sender == "Genesis":
            identity = "Genesis"
        else:
            identity = self.sender.identity

        return collections.OrderedDict({   # FIXED: OrderDict → OrderedDict
            'sender': identity,
            'recipient': self.recipient,
            'value': self.value,
            'time': str(self.time)
        })

    # Sign the transaction
    def sign_transaction(self):
        private_key = self.sender._private_key
        signer = PKCS1_v1_5.new(private_key)

        h = SHA256.new(str(self.to_dict()).encode('utf8'))  # FIXED: SHA → SHA256
        return binascii.hexlify(signer.sign(h)).decode('ascii')


# Create two clients
Sana = Client()
Sarah = Client()

# Create a transaction
t = Transaction(
    Sana,
    Sarah.identity,
    5.0
)

# Sign the transaction
signature = t.sign_transaction()

# Print signature
print(signature)
