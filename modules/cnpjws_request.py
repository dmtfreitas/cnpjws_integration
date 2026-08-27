
# coding: UTF-8

# cnpjws_request.py

import os
import sys
import json
import requests
from config.db import search_cnpj_pending
from config.db import update_status_pending

def cnpjws_request ():

    cnpj = search_cnpj_pending ()
    
    if cnpj is None:
        
        print ('CNPJ with status pending not found!')
        
        return False

    else:

        json_fields = [
            'razao_social', 
        ]
        
        cnpj_cleaned = cnpj.replace ('.', '').replace ('/', '').replace ('-', '').strip ()

        if not cnpj_cleaned.isdigit () == False and len (cnpj_cleaned) == 14:

            cnpjws = f'https://publica.cnpj.ws/cnpj/{cnpj_cleaned}'
            cnpjws_request = requests.get (cnpjws)

            if cnpjws_request.status_code == 200 or cnpjws_request == requests.codes.ok:

                cnpj_data_json = cnpjws_request.json ()
                formatted_data_json = json.dumps (cnpj_data_json, indent=4, ensure_ascii=False)
                
                data = {}
                
                data['cnpj']            = cnpj_data_json['estabelecimento']['cnpj']
                data['nome_fantasia']   = cnpj_data_json['estabelecimento']['nome_fantasia']
                data['tipo_logradouro'] = cnpj_data_json['estabelecimento']['tipo_logradouro']
                data['logradouro']      = cnpj_data_json['estabelecimento']['logradouro']
                data['numero']          = cnpj_data_json['estabelecimento']['numero']
                data['complemento']     = cnpj_data_json['estabelecimento']['complemento']
                data['cep']             = cnpj_data_json['estabelecimento']['cep']
                data['email']           = cnpj_data_json['estabelecimento']['email']
                data['ddd1']            = cnpj_data_json['estabelecimento']['ddd1']
                data['telefone1']       = cnpj_data_json['estabelecimento']['telefone1']
                data['ddd2']            = cnpj_data_json['estabelecimento']['ddd2']
                data['telefone2']       = cnpj_data_json['estabelecimento']['telefone2']
                
                for json_field in json_fields:
                    
                    data[json_field] = cnpj_data_json[json_field]
                    
                data['estado'] = cnpj_data_json['estabelecimento']['estado']['nome']
                data['sigla']  = cnpj_data_json['estabelecimento']['estado']['sigla']
                data['cidade'] = cnpj_data_json['estabelecimento']['cidade']['nome']
                    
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
                    
                    with open (f'json_files\\{cnpj}.json', 'w', encoding='utf-8') as json_file:
                    
                        json.dump (data, json_file, indent=4, ensure_ascii=False)
                        print (f'JSON file - {cnpj}.json created is successful!')
                        
                        update_status_pending (cnpj)
                        print ('status updated for generated!')
                        
                        return True
                    
            else:

                cnpjws_request.raise_for_status ()
                
                return False

        elif not cnpj_cleaned.isdigit () == True or len (cnpj_cleaned) != 14:

            print ('CNPJ incorrect, please, try new again!')
            
            return False

