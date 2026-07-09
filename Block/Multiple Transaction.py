# Import necessary libraries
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
from Crypto.Hash import SHA256   # FIXED: SHA → SHA256
from Crypto.PublicKey import RSA
from Crypto.Signature import PKCS1_v1_5


# Define the Client class
class Client:
    def _init_(self):
        random = Crypto.Random.new().read

        self._private_key = RSA.generate(1024, random)
        self._public_key = self._private_key.publickey()
        self._signer = PKCS1_v1_5.new(self._private_key)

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

    def to_dict(self):
        if self.sender == "Genesis":
            identity = "Genesis"
        else:
            identity = self.sender.identity

        return collections.OrderedDict({   # FIXED: OrderDict → OrderedDict
            'sender': identity,
            'recipient': self.recipient,
            'value': self.value,
            'time': self.time
        })

    def sign_transaction(self):
        private_key = self.sender._private_key
        signer = PKCS1_v1_5.new(private_key)

        h = SHA256.new(str(self.to_dict()).encode('utf8'))  # FIXED: SHA → SHA256
        return binascii.hexlify(signer.sign(h)).decode('ascii')


# Function to display transaction details
def display_transaction(transaction):
    dict = transaction.to_dict()
    print("sender: " + dict['sender'])
    print("recipient: " + dict['recipient'])
    print("value: " + str(dict['value']))
    print("time: " + str(dict['time']))
    print("-------------------------")


# Create clients
Dinesh = Client()
Ramesh = Client()
Seema = Client()
Vijay = Client()


# Create transactions
transactions = []

# Transaction 1: Dinesh sends 15.0 units to Ramesh
t1 = Transaction(Dinesh, Ramesh.identity, 15.0)
t1.sign_transaction()
transactions.append(t1)

# Transaction 2: Dinesh sends 6.0 units to Seema
t2 = Transaction(Dinesh, Seema.identity, 6.0)
t2.sign_transaction()
transactions.append(t2)

# Transaction 3: Ramesh sends 2.0 units to Vijay
t3 = Transaction(Ramesh, Vijay.identity, 2.0)
t3.sign_transaction()
transactions.append(t3)

# Transaction 4: Seema sends 4.0 units to Ramesh
t4 = Transaction(Seema, Ramesh.identity, 4.0)
t4.sign_transaction()
transactions.append(t4)

# Transaction 5: Vijay sends 7.0 units to Seema
t5 = Transaction(Vijay, Seema.identity, 7.0)
t5.sign_transaction()
transactions.append(t5)

# Transaction 6: Ramesh sends 3.0 units to Seema
t6 = Transaction(Ramesh, Seema.identity, 3.0)
t6.sign_transaction()
transactions.append(t6)

# Transaction 7: Seema sends 8.0 units to Dinesh
t7 = Transaction(Seema, Dinesh.identity, 8.0)
t7.sign_transaction()
transactions.append(t7)

# Transaction 8: Seema sends 1.0 units to Ramesh
t8 = Transaction(Seema, Ramesh.identity, 1.0)
t8.sign_transaction()
transactions.append(t8)

# Transaction 9: Vijay sends 5.0 units to Dinesh
t9 = Transaction(Vijay, Dinesh.identity, 5.0)
t9.sign_transaction()
transactions.append(t9)

# Transaction 10: Vijay sends 3.0 units to Ramesh
t10 = Transaction(Vijay, Ramesh.identity, 3.0)
t10.sign_transaction()
transactions.append(t10)


# Display all transactions
for transaction in transactions:
    display_transaction(transaction)
    print("-------------------------")
