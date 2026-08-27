
# coding: UTF-8

# post_webhook_cnpjws.py

import os
import json
import requests

json_raw = '''
{
    "cnpj_raiz": "06099229",
    "razao_social": "ASSUPERO ENSINO SUPERIOR LTDA.",
    "capital_social": "123733534.00",
    "responsavel_federativo": "",
    "atualizado_em": "2026-07-11T03:00:00.000Z",
    "porte": {
        "id": "05",
        "descricao": "Demais"
    },
    "natureza_juridica": {
        "id": "2062",
        "descricao": "Sociedade Empresária Limitada"
    },
    "qualificacao_do_responsavel": {
        "id": 49,
        "descricao": "Sócio-Administrador "
    },
    "socios": [
        {
            "cpf_cnpj_socio": "***377798**",
            "nome": "SANDRA REJANE GOMES MIESSA",
            "tipo": "Pessoa Física",
            "data_entrada": "2022-06-28",
            "cpf_representante_legal": "***000000**",
            "nome_representante": null,
            "faixa_etaria": "61 a 70 anos",
            "atualizado_em": "2026-07-11T03:00:00.000Z",
            "pais_id": "1058",
            "qualificacao_socio": {
                "id": 49,
                "descricao": "Sócio-Administrador "
            },
            "qualificacao_representante": null,
            "pais": {
                "id": "1058",
                "iso2": "BR",
                "iso3": "BRA",
                "nome": "Brasil",
                "comex_id": "105"
            }
        },
        {
            "cpf_cnpj_socio": "***031338**",
            "nome": "LUCAS MIESSA DI GENIO",
            "tipo": "Pessoa Física",
            "data_entrada": "2024-10-22",
            "cpf_representante_legal": "***377798**",
            "nome_representante": "SANDRA REJANE GOMES MIESSA",
            "faixa_etaria": "13 a 20 anos",
            "atualizado_em": "2026-07-11T03:00:00.000Z",
            "pais_id": "1058",
            "qualificacao_socio": {
                "id": 30,
                "descricao": "Sócio ou Acionista Menor (Assistido/Representado) "
            },
            "qualificacao_representante": {
                "id": 14,
                "descricao": "Mãe "
            },
            "pais": {
                "id": "1058",
                "iso2": "BR",
                "iso3": "BRA",
                "nome": "Brasil",
                "comex_id": "105"
            }
        },
        {
            "cpf_cnpj_socio": "***824308**",
            "nome": "JOAO CARLOS DI GENIO",
            "tipo": "Pessoa Física",
            "data_entrada": "2018-01-22",
            "cpf_representante_legal": "***377798**",
            "nome_representante": "SANDRA REJANE GOMES MIESSA",
            "faixa_etaria": "Mais de 80 anos",
            "atualizado_em": "2026-07-11T03:00:00.000Z",
            "pais_id": "1058",
            "qualificacao_socio": {
                "id": 22,
                "descricao": "Sócio"
            },
            "qualificacao_representante": {
                "id": 9,
                "descricao": "Curador "
            },
            "pais": {
                "id": "1058",
                "iso2": "BR",
                "iso3": "BRA",
                "nome": "Brasil",
                "comex_id": "105"
            }
        },
        {
            "cpf_cnpj_socio": "***031138**",
            "nome": "MARIA LUIZA MIESSA DI GENIO",
            "tipo": "Pessoa Física",
            "data_entrada": "2024-10-22",
            "cpf_representante_legal": "***000000**",
            "nome_representante": null,
            "faixa_etaria": "13 a 20 anos",
            "atualizado_em": "2026-07-11T03:00:00.000Z",
            "pais_id": "1058",
            "qualificacao_socio": {
                "id": 22,
                "descricao": "Sócio"
            },
            "qualificacao_representante": null,
            "pais": {
                "id": "1058",
                "iso2": "BR",
                "iso3": "BRA",
                "nome": "Brasil",
                "comex_id": "105"
            }
        },
        {
            "cpf_cnpj_socio": "***815748**",
            "nome": "ANA IDA DI GENIO BARBOSA",
            "tipo": "Pessoa Física",
            "data_entrada": "2004-02-04",
            "cpf_representante_legal": "***000000**",
            "nome_representante": null,
            "faixa_etaria": "Mais de 80 anos",
            "atualizado_em": "2025-11-08T03:00:00.000Z",
            "pais_id": "1058",
            "qualificacao_socio": {
                "id": 22,
                "descricao": "Sócio"
            },
            "qualificacao_representante": null,
            "pais": {
                "id": "1058",
                "iso2": "BR",
                "iso3": "BRA",
                "nome": "Brasil",
                "comex_id": "105"
            }
        },
        {
            "cpf_cnpj_socio": "***030948**",
            "nome": "JOAO CARLOS DI GENIO FILHO",
            "tipo": "Pessoa Física",
            "data_entrada": "2024-10-22",
            "cpf_representante_legal": "***000000**",
            "nome_representante": null,
            "faixa_etaria": "13 a 20 anos",
            "atualizado_em": "2026-07-11T03:00:00.000Z",
            "pais_id": "1058",
            "qualificacao_socio": {
                "id": 22,
                "descricao": "Sócio"
            },
            "qualificacao_representante": null,
            "pais": {
                "id": "1058",
                "iso2": "BR",
                "iso3": "BRA",
                "nome": "Brasil",
                "comex_id": "105"
            }
        },
        {
            "cpf_cnpj_socio": "***205228**",
            "nome": "SILVIA RENATA GOMES MIESSA",
            "tipo": "Pessoa Física",
            "data_entrada": "2024-10-22",
            "cpf_representante_legal": "***000000**",
            "nome_representante": null,
            "faixa_etaria": "51 a 60 anos",
            "atualizado_em": "2026-07-11T03:00:00.000Z",
            "pais_id": "1058",
            "qualificacao_socio": {
                "id": 5,
                "descricao": "Administrador "
            },
            "qualificacao_representante": null,
            "pais": {
                "id": "1058",
                "iso2": "BR",
                "iso3": "BRA",
                "nome": "Brasil",
                "comex_id": "105"
            }
        },
        {
            "cpf_cnpj_socio": "***103748**",
            "nome": "CLAUDIA MEUCCI ANDREATINI",
            "tipo": "Pessoa Física",
            "data_entrada": "2024-10-22",
            "cpf_representante_legal": "***000000**",
            "nome_representante": null,
            "faixa_etaria": "51 a 60 anos",
            "atualizado_em": "2026-07-11T03:00:00.000Z",
            "pais_id": "1058",
            "qualificacao_socio": {
                "id": 5,
                "descricao": "Administrador "
            },
            "qualificacao_representante": null,
            "pais": {
                "id": "1058",
                "iso2": "BR",
                "iso3": "BRA",
                "nome": "Brasil",
                "comex_id": "105"
            }
        },
        {
            "cpf_cnpj_socio": "***224498**",
            "nome": "MARIA DO ROSARIO DE TOLEDO CAMARGO",
            "tipo": "Pessoa Física",
            "data_entrada": "2024-10-22",
            "cpf_representante_legal": "***000000**",
            "nome_representante": null,
            "faixa_etaria": "61 a 70 anos",
            "atualizado_em": "2026-07-11T03:00:00.000Z",
            "pais_id": "1058",
            "qualificacao_socio": {
                "id": 5,
                "descricao": "Administrador "
            },
            "qualificacao_representante": null,
            "pais": {
                "id": "1058",
                "iso2": "BR",
                "iso3": "BRA",
                "nome": "Brasil",
                "comex_id": "105"
            }
        },
        {
            "cpf_cnpj_socio": "***582198**",
            "nome": "MARCUS VINICIUS MATHIAS",
            "tipo": "Pessoa Física",
            "data_entrada": "2024-10-22",
            "cpf_representante_legal": "***000000**",
            "nome_representante": null,
            "faixa_etaria": "61 a 70 anos",
            "atualizado_em": "2026-07-11T03:00:00.000Z",
            "pais_id": "1058",
            "qualificacao_socio": {
                "id": 5,
                "descricao": "Administrador "
            },
            "qualificacao_representante": null,
            "pais": {
                "id": "1058",
                "iso2": "BR",
                "iso3": "BRA",
                "nome": "Brasil",
                "comex_id": "105"
            }
        }
    ],
    "simples": null,
    "estabelecimento": {
        "cnpj": "06099229000101",
        "atividades_secundarias": [
            {
                "id": "8532500",
                "secao": "P",
                "divisao": "85",
                "grupo": "85.3",
                "classe": "85.32-5",
                "subclasse": "8532-5/00",
                "descricao": "Educação superior - graduação e pós-graduação"
            },
            {
                "id": "8533300",
                "secao": "P",
                "divisao": "85",
                "grupo": "85.3",
                "classe": "85.33-3",
                "subclasse": "8533-3/00",
                "descricao": "Educação superior - pós-graduação e extensão"
            },
            {
                "id": "8541400",
                "secao": "P",
                "divisao": "85",
                "grupo": "85.4",
                "classe": "85.41-4",
                "subclasse": "8541-4/00",
                "descricao": "Educação profissional de nível técnico"
            },
            {
                "id": "8542200",
                "secao": "P",
                "divisao": "85",
                "grupo": "85.4",
                "classe": "85.42-2",
                "subclasse": "8542-2/00",
                "descricao": "Educação profissional de nível tecnológico"
            },
            {
                "id": "8599699",
                "secao": "P",
                "divisao": "85",
                "grupo": "85.9",
                "classe": "85.99-6",
                "subclasse": "8599-6/99",
                "descricao": "Outras atividades de ensino não especificadas anteriormente"
            }
        ],
        "cnpj_raiz": "06099229",
        "cnpj_ordem": "0001",
        "cnpj_digito_verificador": "01",
        "tipo": "Matriz",
        "nome_fantasia": "UNIVERSIDADE PAULISTA - UNIP",
        "situacao_cadastral": "Ativa",
        "data_situacao_cadastral": "2004-10-23",
        "data_inicio_atividade": "2004-02-04",
        "nome_cidade_exterior": null,
        "tipo_logradouro": "AVENIDA",
        "logradouro": "PAULISTA",
        "numero": "900",
        "complemento": "1 ANDAR",
        "bairro": "BELA VISTA",
        "cep": "01310100",
        "ddd1": "11",
        "telefone1": "31703700",
        "ddd2": "11",
        "telefone2": "31703613",
        "ddd_fax": null,
        "fax": null,
        "email": "fiscalpaulista@unip.br",
        "situacao_especial": null,
        "data_situacao_especial": null,
        "atualizado_em": "2026-07-11T03:00:00.000Z",
        "atividade_principal": {
            "id": "8531700",
            "secao": "P",
            "divisao": "85",
            "grupo": "85.3",
            "classe": "85.31-7",
            "subclasse": "8531-7/00",
            "descricao": "Educação superior - graduação"
        },
        "pais": {
            "id": "1058",
            "iso2": "BR",
            "iso3": "BRA",
            "nome": "Brasil",
            "comex_id": "105"
        },
        "estado": {
            "id": 26,
            "nome": "São Paulo",
            "sigla": "SP",
            "ibge_id": 35
        },
        "cidade": {
            "id": 3832,
            "nome": "São Paulo",
            "ibge_id": 3550308,
            "siafi_id": "7107"
        },
        "motivo_situacao_cadastral": null,
        "inscricoes_estaduais": []
    }
}
'''

os.system ('cls')

data = json.loads (json_raw)

response_webhook_cnpjws = requests.post (f'http://localhost:8000/webhook/cnpjws', json=data)

if response_webhook_cnpjws.status_code == 200 or response_webhook_cnpjws == requests.codes.ok:

    response_post = response_webhook_cnpjws.json ()
    formatted_response_json = json.dumps (response_post, indent=4, ensure_ascii=False)

    print (formatted_response_json)

else:
    
    response_webhook_cnpjws.raise_for_status ()

exit ()
