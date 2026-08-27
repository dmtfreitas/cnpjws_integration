
# coding: UTF-8

# webhook_cnpjws.py

from fastapi import FastAPI

app = FastAPI ()

@app.post ('/webhook/cnpjws')
def webhook_cnpjws (data: dict):
    
    print (data)
    
    return {
        'received': True
    }

