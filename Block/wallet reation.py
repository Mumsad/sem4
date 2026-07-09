import requests
import json
from base64 import b64encode
rpc_user = 'admin'
rpc_password = 'admin123'
rpc_url = 'http://127.0.0.1:18443/'

credentials = b64encode(f"{rpc_user}:{rpc_password}".encode()).decode("utf-8")
headers = {
    'content-type' : 'application/json',
    'Authorization' : f'Basic {credentials}'
    }
def call_rpc(method, params=[]):
    payload = json.dumps({
        "jsonrpc": "1.0",
        "id": "python-client",
        "method":method,
        "params": params
        })
    response = requets.post(rpv_url, headers +headrers, data=payload)
    return respomse.json()

print("Blockchain Info:", call_rpc("getBlockchaininfo"))
print("Create Wallet:", call_rpc("createwallet", ["student_wallet"]))
print("New address:", call_rpc("getnewaddress"))
print("Lisr Transactions:", call_rpc("listtrancations"))

                               
                            
        
