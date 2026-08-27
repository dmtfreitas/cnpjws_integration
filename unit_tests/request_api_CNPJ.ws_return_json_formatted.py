
# coding: UTF-8

# request_api_CNPJ.ws_return_json_formatted.py

import os
import json
import requests

os.system ('cls')
cnpj = input ('Enter CNPJ: ')
os.system ('cls')

cnpjws_request = requests.get (f'https://publica.cnpj.ws/cnpj/{cnpj}')

if cnpjws_request.status_code == 200 or cnpjws_request == requests.codes.ok:

    cnpjws_data_json = cnpjws_request.json ()
    formatted_data_json = json.dumps (cnpjws_data_json, indent=4, ensure_ascii=False)

    print (formatted_data_json)

else:

     cnpjws_request.raise_for_status ()

exit ()
