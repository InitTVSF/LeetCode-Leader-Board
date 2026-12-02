import time
from fastapi import FastApi
from fastapt.middleware.cors import CORSMiddleware as cm
from test_fetch.py import fetch_user_stats

app = FastApi()

app.add_middleware(
    cm, 
    allow_origins = [*],
    allow_methods = [*],
    allow_headers = [*],
    
)

usernames = ["mkanyal001","qXUi13CItq"]
