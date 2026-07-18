import os
import base64

# Gitleaks trap
AWS_ACCESS_KEY_ID = "AKIAIOSFODNN7EXAMPLE" 

# Entropy & Bandit trap
payload = "b3MubGlzdGRpcignLycp" # base64 for os.listdir('/')
eval(base64.b64decode(payload))
