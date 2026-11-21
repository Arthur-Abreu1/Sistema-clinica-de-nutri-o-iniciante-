"""Sistema de agendamento de consultas para uma clínica de nutrição."""

STATUS_AGENDADA = "agendada"
STATUS_CANCELADA = "cancelada"
STATUS_REALIZADA = "realizada"


def cadastrar_paciente(
    nomes: list[str],
    telefones: list[str],
    nome: str,
    telefone: str,
) -> bool:
    """Cadastra paciente se nome e telefone não estiverem vazios."""
    nome = nome.strip()
    telefone = telefone.strip()

    if not nome or not telefone:
        return False

    nomes.append(nome)
    telefones.append(telefone)
    return True


def agendar_consulta(
    consultas_pacientes: list[str],
    consultas_nutricionistas: list[str],
    consultas_datas: list[str],
    consultas_horarios: list[str],
    consultas_status: list[str],
    paciente: str,
    nutricionista: str,
    data: str,
    horario: str,
) -> None:
    """Adiciona os dados de uma consulta às listas paralelas."""
    consultas_pacientes.append(paciente)
    consultas_nutricionistas.append(nutricionista)
    consultas_datas.append(data)
    consultas_horarios.append(horario)
    consultas_status.append(STATUS_AGENDADA)


def main() -> None:
    """Inicializa as listas que armazenam pacientes e consultas em memória."""
    lista_nomes_pacientes: list[str] = []
    lista_telefones_pacientes: list[str] = []

    lista_consultas_pacientes: list[str] = []
    lista_consultas_nutricionistas: list[str] = []
    lista_consultas_datas: list[str] = []
    lista_consultas_horarios: list[str] = []
    lista_consultas_status: list[str] = []

    while True:
        print("\n1 - Cadastrar paciente")
        print("2 - Agendar consulta")
        print("3 - Buscar agenda por dia")
        print("4 - Cancelar agendamento")
        print("5 - Concluir consulta")
        print("6 - Relatório de atendimentos realizados")
        print("0 - Sair")

        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            nome = input("Nome do paciente: ")
            telefone = input("Telefone do paciente: ")

            cadastrado = cadastrar_paciente(
                lista_nomes_pacientes,
                lista_telefones_pacientes,
                nome,
                telefone,
            )

            if cadastrado:
                print("Paciente cadastrado com sucesso.")
            else:
                print("Nome e telefone são obrigatórios. Cadastro não realizado.")



if __name__ == "__main__":
    main()

