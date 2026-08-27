
# coding: UTF-8

# main.py

import time
from modules.cnpjws_request import cnpjws_request
from modules.json_file_sending import json_file_sending
from modules.post_webhook_cnpjws import post_webhook_cnpjws

while True:
    
    
    
    result_cnpjws_request = cnpjws_request ()

    if result_cnpjws_request == True:
    
        print ('cnpjws_request() executed is successful!')
        time.sleep (1.5)
        
        result_json_file_sending = json_file_sending ()
    
        if type (result_json_file_sending) == dict:
            
            print ('json_file_sending() executed is successfull!')
            time.sleep (1.5)
            
            result_post_webhook_cnpjws = post_webhook_cnpjws ()
            
            if result_post_webhook_cnpjws == True:
    
                print ('post_webhook_cnpjws() executed is successfull!')
                time.sleep (1.5)

    print ('estou no continue')
    time.sleep (60.5)
    continue
