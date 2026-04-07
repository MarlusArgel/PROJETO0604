import requests
import time
import subprocess
import os
import signal


def run_tests():
    base_url = "http://127.0.0.1:8000"
    
    print("Testes da API")
    
    print("\n1. Cadastrando um aluno...")
    aluno_data = {"nome": "João Silva", "email": "joao@email.com"}
    r = requests.post(f"{base_url}/alunos", json=aluno_data)
    print(f"Status: {r.status_code}, Resposta: {r.json()}")
    assert r.status_code == 200 and r.json()["nome"] == "João Silva", "Erro ao criar aluno"
    
    print("\n2. Listando os alunos...")
    r = requests.get(f"{base_url}/alunos")
    print(f"Status: {r.status_code}, Resposta: {r.json()}")
    assert r.status_code == 200 and len(r.json()) > 0, "Erro ao listar alunos"
    
    print("\n3. Cadastrando um curso pago com desconto...")
    curso_pago = {
        "codigo": 101,
        "titulo": "Python Avançado",
        "preco": 100.0,
        "tipo": 2,
        "desconto_percentual": 10.0
    }
    r = requests.post(f"{base_url}/cursos", json=curso_pago)
    print(f"Status: {r.status_code}, Resposta: {r.json()}")
    assert r.status_code == 200 and r.json()["preco_final"] == 90.0, "Erro no preço final do curso pago"
    
    print("\n4. Cadastrando um curso gratuito...")
    curso_gratis = {
        "codigo": 102,
        "titulo": "Introdução à Programação",
        "preco": 50.0, 
        "tipo": 1
    }
    r = requests.post(f"{base_url}/cursos", json=curso_gratis)
    print(f"Status: {r.status_code}, Resposta: {r.json()}")
    assert r.status_code == 200 and r.json()["preco_final"] == 0.0, "Erro no preço final do curso gratuito"
    
    print("\n5. Listando todos os cursos...")
    r = requests.get(f"{base_url}/cursos")
    print(f"Status: {r.status_code}, Resposta: {r.json()}")
    assert r.status_code == 200 and len(r.json()) == 2, "Erro ao listar todos os cursos"
    
    print("\n6. Buscando o curso 101...")
    r = requests.get(f"{base_url}/cursos/101")
    print(f"Status: {r.status_code}, Resposta: {r.json()}")
    assert r.status_code == 200 and r.json()["codigo"] == 101, "Erro ao buscar curso por código"
    
    print("\n7. Atualizando o preço do curso 101 para 200.0...")
    r = requests.put(f"{base_url}/cursos/101/preco", json={"novo_preco": 200.0})
    print(f"Status: {r.status_code}, Resposta: {r.json()}")
    assert r.status_code == 200 and r.json()["preco_final"] == 180.0, "Erro ao atualizar preço do curso"
    
    print("\n8. Verificando o preço final do curso 101...")
    r = requests.get(f"{base_url}/cursos/101/preco-final")
    print(f"Status: {r.status_code}, Resposta: {r.json()}")
    assert r.status_code == 200 and r.json()["preco_final"] == 180.0, "Erro ao verificar preço final"
    
    print("\n9. Testando o endpoint de detalhes do curso 101...")
    r = requests.get(f"{base_url}/cursos/101/detalhado")
    print(f"Status: {r.status_code}, Resposta: {r.json()}")
    assert r.status_code == 200 and r.json()["tipo_do_curso_formatado"] == "Pago", "Erro no endpoint detalhado"

    print("\n--- Todos os Testes Passaram com Sucesso! Sua API está Show! ---")

if __name__ == "__main__":
    env = os.environ.copy()
    env["PYTHONPATH"] = os.path.abspath(os.path.join(os.path.dirname(__file__), os.pardir))
    proc = subprocess.Popen(["python3", "main.py"], cwd="/home/ubuntu/cursos_api_organizado", env=env)
    
    time.sleep(3)
    
    try:
        run_tests()
    finally:
        os.kill(proc.pid, signal.SIGTERM)
