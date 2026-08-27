
# coding: UTF-8

# json_file_sending.py

import os
import sys
import json
from config.db import search_cnpj_generated
from config.db import update_status_generated

def json_file_sending ():
    
    cnpj = search_cnpj_generated ()
    
    if cnpj is None:
        
        print ('Not found CNPJ with status pending is moment!')
        
        return False

    else:

        CURRENT_DIR = os.path.dirname (os.path.abspath (__file__))
        PARENT_DIR = os.path.abspath (os.path.join (CURRENT_DIR, '..'))
        sys.path.append (PARENT_DIR)

        JSON_DIR = os.path.abspath (os.path.join (PARENT_DIR, 'json_files'))

        if not os.path.exists (JSON_DIR):
            
            print (f'Not found path: {JSON_DIR}')
            print ('Creating Path json_files with mkdir!')
            
            os.mkdir ('json_files')

            return False
            
        else:
            
            with open (f'{JSON_DIR}\\{cnpj}.json', 'r', encoding='UTF-8') as json_file:
                
                data = json.load (json_file)
                
                return data

