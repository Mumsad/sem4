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
from Crypto.Hash import SHA256
from Crypto.PublicKey import RSA
from Crypto.Signature import PKCS1_v1_5

# Define the Client class
class Client:
    def _init_(self):
        # Generate a cryptographically secure random number
        random_gen = Crypto.Random.new().read
        # Generate a private key using RSA with a key size of 1024 bits
        self.private_key = RSA.generate(1024, random_gen)
        # Derive the public key from the private key
        self.public_key = self.private_key.publickey()
        # Create a signer object using the private key
        self.signer = PKCS1_v1_5.new(self.private_key)

    # Property to get the client's identity (public key in hexadecimal format)
    @property
    def identity(self):
        # Export the public key in DER format, convert it to hexadecimal, and decode it to ASCII
        return binascii.hexlify(self.public_key.exportKey(format='DER')).decode('ascii')


# Define the Transaction class
class Transaction:
    def _init_(self, sender, recipient, value):
        # Initialize the transaction with sender, recipient, value, and timestamp
        self.sender = sender
        self.recipient = recipient
        self.value = value
        self.time = datetime.datetime.now()

    # Convert the transaction to an ordered dictionary
    def to_dict(self):
        if self.sender == "Genesis":
            identity = "Genesis"  # Special case for the genesis transaction
        else:
            identity = self.sender.identity  # Use the sender's public key as identity
        return collections.OrderedDict({
            'sender': identity,
            'recipient': self.recipient,
            'value': self.value,
            'time': self.time
        })

    # Sign the transaction using the sender's private key
    def sign_transaction(self):
        private_key = self.sender.private_key  # Get the sender's private key
        signer = PKCS1_v1_5.new(private_key)  # Create a signer object
        h = SHA256.new(str(self.to_dict()).encode('utf8'))  # Hash the transaction data
        return binascii.hexlify(signer.sign(h)).decode('ascii')  # Sign the hash and return the signature


# Function to display transaction details
def display_transaction(transaction):
    dict = transaction.to_dict()  # Convert the transaction to a dictionary
    print("sender: " + dict['sender'])  # Print the sender's identity
    print("recipient: " + dict['recipient'])  # Print the recipient's identity
    print("value: " + str(dict['value']))  # Print the transaction value
    print("time: " + str(dict['time']))  # Print the transaction timestamp
    print("----------------------------------")


# Define the Block class
class Block:
    def _init_(self):
        self.verified_transactions = []  # List to store verified transactions
        self.previous_block_hash = ""  # Hash of the previous block
        self.Nonce = ""  # Nonce for proof-of-work
        self.last_block_hash = ""  # Hash of the last block in the chain

    # Method to display the blockchain
    def dump_blockchain(self):
        print("Number of blocks in the chain: " + str(len(self)))
        for x in range(len(self)):
            block_temp = self[x]  # Get the current block
            print("block # " + str(x))  # Print the block number
            for transaction in block_temp.verified_transactions:  # Loop through transactions in the block
                display_transaction(transaction)  # Display transaction details
                print('----------------------------------')
        print("=====================================")

Dinesh = Client()
 t0 = Transaction(
     "Genesis",
     Dinesh.Identity,
     500.0
     )
 block0 = Block()
 block0.previous_bloack.hash = None
 block0.Nonce = None
 block0.verified_transactions.append(t0)

 digest = hash(block0)
 last_block_hash = digest

TPCoins = []
TPCoins.append(block0)
Block.dump_blockchain(TPCoins)
