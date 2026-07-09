import requests
import json
from base64 import b64encode

# Basic RPC credentials and URLs
rpc_user = 'admin'
rpc_password = 'admin123'
rpc_port = 18443  # regtest port
base_url = f'http://127.0.0.1:{rpc_port}/'

# Encode credentials
credentials = b64encode(f"{rpc_user}:{rpc_password}".encode("utf-8")).decode("utf-8")
headers = {
    'Content-Type': 'application/json',
    'Authorization': f'Basic {credentials}'
}

# General RPC call (non-wallet)
def call_rpc(method, params=[]):
    payload = json.dumps({
        "jsonrpc": "1.0",
        "id": "python-client",
        "method": method,
        "params": params
    })
    response = requests.post(base_url, headers=headers, data=payload)
    return response.json()

# Wallet-specific RPC call
def call_wallet_rpc(wallet_name, method, params=[]):
    wallet_url = f'http://127.0.0.1:{rpc_port}/wallet/{wallet_name}'
    payload = json.dumps({
        "jsonrpc": "1.0",
        "id": "python-client",
        "method": method,
        "params": params
    })
    response = requests.post(wallet_url, headers=headers, data=payload)
    return response.json()

# Step 1: Get Blockchain Info
info = call_rpc("getblockchaininfo")
print("Blockchain Info:\n", json.dumps(info, indent=4))

# Step 2: Create Wallet
wallet_name = "student_wallet_2C"
call_rpc("createwallet", [wallet_name])
print(f"Wallet Created: {wallet_name}")

# Step 3: Get New Address from wallet
address_resp = call_wallet_rpc(wallet_name, "getnewaddress")
btc_address = address_resp["result"]
print(f"New BTC Address: {btc_address}")

# Step 4: Generate 101 Blocks to the Address
mined_blocks = call_rpc("generatetoaddress", [101, btc_address])
print(f"Blocks Mined: {len(mined_blocks['result'])}")

# Step 5: Check Wallet Balance
balance = call_wallet_rpc(wallet_name, "getbalance")
print(f"Wallet Balance: {balance['result']} BTC")

# Step 6: Generate Another Address to Receive BTC
recipient_resp = call_wallet_rpc(wallet_name, "getnewaddress")
recipient_address = recipient_resp["result"]
print(f"Recipient Address: {recipient_address}")

# Step 7: Send 0.5 BTC to Recipient Address
send_tx = call_wallet_rpc(wallet_name, "sendtoaddress", [recipient_address, 0.5])
print(f"Transaction ID: {send_tx['result']}")

# Step 8: List Recent Transactions
transactions = call_wallet_rpc(wallet_name, "listtransactions")
print("Recent Transactions:\n", json.dumps(transactions["result"], indent=4))

# Step 9: Check Current Mempool (Unconfirmed TXIDs)
mempool = call_rpc("getrawmempool")
print(f"Mempool Transaction IDs: {mempool['result']}")
