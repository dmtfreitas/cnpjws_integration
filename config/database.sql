DROP DATABASE IF EXISTS registration_clients;
CREATE DATABASE IF NOT EXISTS registration_clients;

USE registration_clients;

DROP TABLE IF EXISTS users_requests;
CREATE TABLE IF NOT EXISTS users_requests (
    id INT UNSIGNED PRIMARY KEY AUTO_INCREMENT NOT NULL,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(150) UNIQUE NOT NULL,
    status ENUM('active', 'inactive') DEFAULT 'active' NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP NOT NULL,
	updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP NOT NULL
) ENGINE=InnoDB CHARSET=latin1 COLLATE=latin1_general_ci; 

DROP TABLE IF EXISTS registration_requests;
CREATE TABLE IF NOT EXISTS registration_requests (
    id INT UNSIGNED PRIMARY KEY AUTO_INCREMENT NOT NULL,
    internal_code VARCHAR(30) NOT NULL,
    cnpj CHAR(14) UNIQUE NOT NULL,
    relationship_type VARCHAR(30) NOT NULL,
    requested_by_id INT UNSIGNED NOT NULL,
    destination_system VARCHAR(50) NOT NULL,
    status ENUM('pending', 'generated', 'sent', 'finished') DEFAULT 'pending' NOT NULL,
    notes VARCHAR(255) NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP NOT NULL,
	updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP NOT NULL,
	CONSTRAINT registration_requests_ibfk1 FOREIGN KEY (requested_by_id) REFERENCES users_requests(id) ON DELETE CASCADE
) ENGINE=InnoDB CHARSET=latin1 COLLATE=latin1_general_ci;

-- INSERT users_requests
INSERT INTO users_requests (name, email, status) VALUES ('Ana Martins', 'ana.martins@consultreg.com.br', 'active');
INSERT INTO users_requests (name, email, status) VALUES ('Carlos Souza', 'carlos.souza@consultreg.com.br', 'active'); 
INSERT INTO users_requests (name, email, status) VALUES ('Juliana Ferreira', 'juliana.ferreira@consultreg.com.br', 'active');
INSERT INTO users_requests (name, email, status) VALUES ('Rafael Lima', 'rafael.lima@consultreg.com.br', 'active');
INSERT INTO users_requests (name, email, status) VALUES ('Mariana Costa', 'mariana.costa@consultreg.com.reg', 'inactive');

-- INSERT registration_requests
INSERT INTO registration_requests (internal_code, cnpj, relationship_type, requested_by_id, destination_system, status, notes) VALUES ('CLI-000001', '56277197000165', 'client', 1, 'ERP', 'pending', 'Novo cliente aguardando consulta cadastral');
INSERT INTO registration_requests (internal_code, cnpj, relationship_type, requested_by_id, destination_system, status, notes) VALUES ('CLI-000002', '11319526000155', 'client', 2, 'CRM', 'pending', 'Cadastro solicitado pelo setor comercial');
INSERT INTO registration_requests (internal_code, cnpj, relationship_type, requested_by_id, destination_system, status, notes) VALUES ('FOR-000001', '07342331000159', 'supplier', 3, 'ERP', 'sent', 'Fornecedor já enviado para integração');
INSERT INTO registration_requests (internal_code, cnpj, relationship_type, requested_by_id, destination_system, status, notes) VALUES ('FIL-000001', '07342331000825', 'branch', 1, 'WMS', 'pending', 'Cadastro de filial para integração logística');
INSERT INTO registration_requests (internal_code, cnpj, relationship_type, requested_by_id, destination_system, status, notes) VALUES ('PAR-000001', '06099229000101', 'partner', 4, 'CRM', 'pending', 'Parceiro comercial aguardando processamento');