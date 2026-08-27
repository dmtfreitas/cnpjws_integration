
# coding: UTF-8

# post_webhook_cnpjws.py

import os
import json
import requests
from config.db import search_cnpj_generated
from config.db import update_status_generated
from modules.json_file_sending import json_file_sending

def post_webhook_cnpjws ():
    
    cnpj = search_cnpj_generated ()
            
    if cnpj is None:
        
        print ('CNPJ with status generated not found!')
        
        return False
        
    else:
    
        data = json_file_sending ()
        
        if data is None:
            
            print ('Not found data in file JSON is moment!')
            
            return False
            
        else:

            response_webhook_cnpjws = requests.post (f'http://localhost:8000/webhook/cnpjws', json=data)

            if response_webhook_cnpjws.status_code == 200 or response_webhook_cnpjws == requests.codes.ok:

                response_post = response_webhook_cnpjws.json ()
                formatted_response_json = json.dumps (response_post, indent=4, ensure_ascii=False)

                print (formatted_response_json)

                update_status_generated (cnpj)
                print ('status updated for sent!')
                
                return True

            else:
                
                response_webhook_cnpjws.raise_for_status ()
                
                return False

