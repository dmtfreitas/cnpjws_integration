
# coding: UTF-8

# db.py

import mysql.connector

# database_connect
def database_connect ():
    
    connect_registration_clients = mysql.connector.connect (
        host='localhost',
        port=3307,
        user='root',
        password='',
        database='registration_clients'
    )

    return connect_registration_clients

# search_cnpj_pending
def search_cnpj_pending ():

    sql_search_cnpj_pending = """
        SELECT
            cnpj
        FROM registration_requests
        WHERE status = 'pending'
        ORDER BY id DESC
        LIMIT 1;
    """
    
    connect_registration_clients = database_connect ()
    cursor = connect_registration_clients.cursor ()
    
    cursor.execute (sql_search_cnpj_pending)

    cnpj = cursor.fetchone ()

    cursor.close ()
    connect_registration_clients.close ()

    if cnpj is None:
        
        return None

    return cnpj[0]

# search_cnpj_generated
def search_cnpj_generated ():

    sql_search_cnpj_generated = """
        SELECT
            cnpj
        FROM registration_requests
        WHERE status = 'generated'
        ORDER BY id DESC
        LIMIT 1;
    """
    
    connect_registration_clients = database_connect ()
    cursor = connect_registration_clients.cursor ()
    
    cursor.execute (sql_search_cnpj_generated)

    cnpj = cursor.fetchone ()

    cursor.close ()
    connect_registration_clients.close ()

    if cnpj is None:
        
        return None

    return cnpj[0]
    
# search_cnpj_generated
def search_cnpj_generated ():

    sql_search_cnpj_generated = """
        SELECT
            cnpj
        FROM registration_requests
        WHERE status = 'generated'
        ORDER BY id DESC
        LIMIT 1;
    """
    
    connect_registration_clients = database_connect ()
    cursor = connect_registration_clients.cursor ()
    
    cursor.execute (sql_search_cnpj_generated)

    cnpj = cursor.fetchone ()

    cursor.close ()
    connect_registration_clients.close ()

    if cnpj is None:
        
        return None

    return cnpj[0]

# search_cnpj_sent
def search_cnpj_sent ():

    sql_search_cnpj_sent = """
        SELECT
            cnpj
        FROM registration_requests
        WHERE status = 'sent'
        ORDER BY id DESC
        LIMIT 1;
    """
    
    connect_registration_clients = database_connect ()
    cursor = connect_registration_clients.cursor ()
    
    cursor.execute (sql_search_cnpj_sent)

    cnpj = cursor.fetchone ()

    cursor.close ()
    connect_registration_clients.close ()

    if cnpj is None:
        
        return None

    return cnpj[0]

# search_cnpj_finished
def search_cnpj_finished ():

    sql_search_cnpj_finished = """
        SELECT
            cnpj
        FROM registration_requests
        WHERE status = 'finished'
        ORDER BY id DESC
        LIMIT 1;
    """
    
    connect_registration_clients = database_connect ()
    cursor = connect_registration_clients.cursor ()
    
    cursor.execute (sql_search_cnpj_finished)

    cnpj = cursor.fetchone ()

    cursor.close ()
    connect_registration_clients.close ()

    if cnpj is None:
        
        return None

    return cnpj[0]

# update_status_pending
def update_status_pending (cnpj):
    
    sql_update_status_pending = """
        UPDATE
            registration_requests
        SET status = %s
        WHERE cnpj = %s
    """

    connect_registration_clients = database_connect ()
    cursor = connect_registration_clients.cursor ()

    values = ('generated', cnpj)

    cursor.execute (sql_update_status_pending, values)
    
    connect_registration_clients.commit ()
    
    cursor.close ()
    connect_registration_clients.close ()

# update_status_generated
def update_status_generated (cnpj):
    
    sql_update_status_pending = """
        UPDATE
            registration_requests
        SET status = %s
        WHERE cnpj = %s
    """

    connect_registration_clients = database_connect ()
    cursor = connect_registration_clients.cursor ()

    values = ('sent', cnpj)

    cursor.execute (sql_update_status_pending, values)
    
    connect_registration_clients.commit ()
    
    cursor.close ()
    connect_registration_clients.close ()

# update_status_sent
def update_status_sent (cnpj):
    
    sql_update_status_pending = """
        UPDATE
            registration_requests
        SET status = %s
        WHERE cnpj = %s
    """

    connect_registration_clients = database_connect ()
    cursor = connect_registration_clients.cursor ()

    values = ('finished', cnpj)

    cursor.execute (sql_update_status_pending, values)
    
    connect_registration_clients.commit ()
    
    cursor.close ()
    connect_registration_clients.close ()

