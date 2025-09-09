

from typing import List, Dict, Optional

Paciente = Dict[str, object]  


def input_nao_vazio(prompt: str) -> str:
    while True:
        s = input(prompt).strip()
        if s:
            return s
        print("Entrada vazia. Tente novamente.")


def input_idade(prompt: str) -> int:
    while True:
        s = input(prompt).strip()
        try:
            idade = int(s)
            if idade < 0 or idade > 130:
                print("Idade inválida. Informe um número entre 0 e 130.")
                continue
            return idade
        except ValueError:
            print("Valor inválido. Digite um número inteiro para a idade.")


def normaliza_nome(nome: str) -> str:
    # normaliza para comparação sem acentos e case-insensitive
    import unicodedata
    return ''.join(
        c for c in unicodedata.normalize('NFD', nome.lower())
        if unicodedata.category(c) != 'Mn'
    ).strip()


def cadastrar_paciente(pacientes: List[Paciente]) -> None:
    print("\n--- Cadastro de Paciente ---")
    nome = input_nao_vazio("Nome do paciente: ")
    idade = input_idade("Idade: ")
    telefone = input_nao_vazio("Telefone: ")
    pacientes.append({"nome": nome, "idade": idade, "telefone": telefone})
    print("✅ Paciente cadastrado com sucesso!")


def calcular_estatisticas(pacientes: List[Paciente]) -> Optional[dict]:
    if not pacientes:
        return None
    total = len(pacientes)
    idades = [int(p["idade"]) for p in pacientes]
    media = sum(idades) / total
    # Mais novo e mais velho: em caso de empate, pega o primeiro cadastrado
    mais_novo = min(pacientes, key=lambda p: p["idade"])
    mais_velho = max(pacientes, key=lambda p: p["idade"])
    return {
        "total": total,
        "media": media,
        "mais_novo": mais_novo,
        "mais_velho": mais_velho,
    }


def exibir_estatisticas(pacientes: List[Paciente]) -> None:
    print("\n--- Estatísticas ---")
    stats = calcular_estatisticas(pacientes)
    if stats is None:
        print("Ainda não há pacientes cadastrados.")
        return
    print(f"Número total de pacientes: {stats['total']}")
    print(f"Idade média: {stats['media']:.1f} anos")
    mn = stats["mais_novo"]
    mv = stats["mais_velho"]
    print(f"Paciente mais novo: {mn['nome']} ({mn['idade']} anos)")
    print(f"Paciente mais velho: {mv['nome']} ({mv['idade']} anos)")


def buscar_paciente(pacientes: List[Paciente]) -> None:
    print("\n--- Buscar Paciente ---")
    termo = input_nao_vazio("Digite o nome (ou parte do nome): ")
    termo_norm = normaliza_nome(termo)
    resultados = [
        p for p in pacientes
        if termo_norm in normaliza_nome(str(p["nome"]))
    ]
    if not resultados:
        print("Nenhum paciente encontrado.")
        return
    print(f"Encontrados {len(resultados)} paciente(s):")
    for i, p in enumerate(resultados, start=1):
        print(f"{i}. {p['nome']} | {p['idade']} anos | {p['telefone']}")


def listar_pacientes(pacientes: List[Paciente]) -> None:
    print("\n--- Lista de Pacientes ---")
    if not pacientes:
        print("Nenhum paciente cadastrado.")
        return
    # Ordena alfabeticamente por nome (case-insensitive, sem acento)
    pacientes_ordenados = sorted(
        pacientes,
        key=lambda p: normaliza_nome(str(p["nome"]))
    )
    for i, p in enumerate(pacientes_ordenados, start=1):
        print(f"{i}. {p['nome']} | {p['idade']} anos | {p['telefone']}")


def menu() -> None:
    pacientes: List[Paciente] = []
    opcoes = {
        "1": cadastrar_paciente,
        "2": exibir_estatisticas,
        "3": buscar_paciente,
        "4": listar_pacientes,
    }

    while True:
        print("\n  SISTEMA CLÍNICA MEDICA  VIDA+ ")
        print("1. Cadastrar paciente")
        print("2. Ver estatísticas")
        print("3. Buscar paciente")
        print("4. Listar todos os pacientes")
        print("5. Sair")
        escolha = input("Escolha uma opção: ").strip()

        if escolha == "5":
            print("Encerrando... Até logo!")
            break
        elif escolha in opcoes:
            try:
                opcoes[escolha](pacientes)
            except Exception as e:
                print(f"Ocorreu um erro durante a operação: {e}")
        else:
            print("Opção inválida. Tente novamente.")


if __name__ == "__main__":
    try:
        menu()
    except KeyboardInterrupt:
        print("\nEncerrado pelo usuário.")
