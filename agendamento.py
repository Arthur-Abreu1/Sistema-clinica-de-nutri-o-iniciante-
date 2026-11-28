"""Sistema de agendamento de consultas para uma clínica de nutrição."""

STATUS_AGENDADA = "agendada"
STATUS_CANCELADA = "cancelada"
STATUS_REALIZADA = "realizada"

HORARIO_ABERTURA = "08:00"
HORARIO_FECHAMENTO = "18:00"

VALOR_CONSULTA = 150.0

NUTRICIONISTA_1 = "Dra. Arthur"
NUTRICIONISTA_2 = "Dra. Matheus"

NUTRICIONISTAS = [NUTRICIONISTA_1, NUTRICIONISTA_2]


from datetime import datetime, time, timedelta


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


def paciente_cadastadro(nomes: list[str], nome: str) -> bool:
    """Verifica se o paciente já está cadastrado."""
    return nome in nomes


def validar_agendamentos(
    consultas_nutricionistas: list[str],
    consultas_datas: list[str],
    consultas_horarios: list[str],
    consultas_status: list[str],
    nutricionista: str,
    data: str,
    horario: str,
) -> str | None:
    """Valida nutricionista, data, horário e conflitos de agenda."""
    if nutricionista not in NUTRICIONISTAS:
        return "Nutricionista inválido."

    try:
        data_valida = datetime.strptime(data, "%d/%m/%Y").date()
        horario_valido = datetime.strptime(horario, "%H:%M").time()
    except ValueError:
        return "Data ou horário inválidos. Use DD/MM/AAAA e HH:MM."

    inicio_novo = datetime.combine(data_valida, horario_valido)
    fim_novo = inicio_novo + timedelta(hours=1)

    abertura = datetime.combine(
        data_valida,
        time.fromisoformat(HORARIO_ABERTURA),
    )
    fechamento = datetime.combine(
        data_valida,
        time.fromisoformat(HORARIO_FECHAMENTO),
    )

    # Rejeita consultas que comecem antes da abertura ou terminem após o fechamento.
    if inicio_novo < abertura or fim_novo > fechamento:
        return "A consulta deve ocorrer dentro do expediente, das 08:00 às 18:00."

    # Percorre as consultas existentes; o índice aponta para o mesmo registro nas listas paralelas.
    for indice in range(len(consultas_status)):
        # Só verifica conflito com o mesmo nutricionista e consultas ainda agendadas.
        if (
            consultas_nutricionistas[indice] != nutricionista
            or consultas_status[indice] != STATUS_AGENDADA
        ):
            continue

        data_existente = datetime.strptime(
            consultas_datas[indice],
            "%d/%m/%Y",
        ).date()
        horario_existente = datetime.strptime(
            consultas_horarios[indice],
            "%H:%M",
        ).time()
        inicio_existente = datetime.combine(data_existente, horario_existente)
        fim_existente = inicio_existente + timedelta(hours=1)

        # Há conflito se o intervalo novo se sobrepõe ao de uma consulta existente.
        if inicio_novo < fim_existente and inicio_existente < fim_novo:
            return "Conflito: o nutricionista já possui uma consulta nesse intervalo."

    # None indica que todas as validações passaram e o horário está disponível.
    return None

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

    print("========================================")
    print(" SISTEMA DE AGENDAMENTO - CLÍNICA       ")
    print("========================================")

    opcao = ""

    while opcao != "0":
        # Exibe as operações disponíveis
        print("\n1 - Cadastrar paciente")
        print("2 - Agendar consulta")
        print("3 - Buscar agenda por dia")
        print("4 - Cancelar agendamento/Excluir consulta")
        print("5 - Concluir consulta")
        print("6 - Relatório de atendimentos realizados e faturamento")
        print("0 - Sair do sistema")

        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            # Lê os dados do paciente e tenta adicioná-los às listas.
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

        elif opcao =="2":
            # Coleta os dados da consulta e confirma que o paciente está cadastrado.
            paciente = input("Nome do paciente: ").strip()
            nutricionista = input("Nome do nutricionista: ")
            data = input("Data da consulta (DD/MM/AAAA): ")
            horario = input("Horário da consulta (HH:MM): ")

            if not paciente_cadastadro(lista_nomes_pacientes, paciente):
                print("Paciente não cadastrado. Por favor, cadastre o paciente antes de agendar a consulta.")
            else:
                erro = validar_agendamentos(
                    lista_consultas_nutricionistas,
                    lista_consultas_datas,
                    lista_consultas_horarios,
                    lista_consultas_status,
                    nutricionista.strip(),
                    data.strip(),
                    horario.strip(),
                )

                if erro is not None:
                    print(erro)
                else:
                    agendar_consulta(
                        lista_consultas_pacientes,
                        lista_consultas_nutricionistas,
                        lista_consultas_datas,
                        lista_consultas_horarios,
                        lista_consultas_status,
                        paciente,
                        nutricionista.strip(),
                        data.strip(),
                        horario.strip(),
                    )
                    print("Consulta agendada com sucesso.")

        elif opcao == "3" :
            # Percorre as consultas e exibe as que correspondem à data informada.
            data_busca = input("Data da agenda (DD/MM/AAAA): ").strip()
            encontrou = False

            for paciente, nutricionista, data, horario, status in zip(
                lista_consultas_pacientes,
                lista_consultas_nutricionistas,
                lista_consultas_datas,
                lista_consultas_horarios,
                lista_consultas_status,
            ):
                if data == data_busca:
                    print(
                        f"{horario}, {paciente} | {nutricionista}, {status}"
                    )
                    encontrou = True

            if not encontrou:
                print("Não há consultas para esse dia.")

        elif opcao == "4" :
            # Recebe os dados da consulta e escolhe entre cancelar ou excluir permanentemente.
            paciente = input("Nome do paciente: ").strip()
            nutricionista = input("Nome do nutricionista: ").strip()
            data = input("Data da consulta (DD/MM/AAAA): ").strip()
            horario = input("Horário da consulta (HH:MM): ").strip()
            acao = input("Digite 1 para cancelar ou 2 para excluir: ").strip()

            # Procura a consulta agendada pelo conjunto de dados informado.
            indice_encontrado = None
            for indice in range(len(lista_consultas_status)):
                if (
                    lista_consultas_pacientes[indice] == paciente
                    and lista_consultas_nutricionistas[indice] == nutricionista
                    and lista_consultas_datas[indice] == data
                    and lista_consultas_horarios[indice] == horario
                    and lista_consultas_status[indice] == STATUS_AGENDADA
                ):
                    indice_encontrado = indice
                    break


            if indice_encontrado is None:
                print("Agendamento não encontrado ou já cancelado.")
            elif acao == "1":
                # Mantém o registro e altera o status para preservar o histórico.
                lista_consultas_status[indice_encontrado] = STATUS_CANCELADA
                print("Agendamento cancelado com sucesso.")
            elif acao == "2":
                # Remove o mesmo índice de todas as listas para mantê-las sincronizadas.
                lista_consultas_pacientes.pop(indice_encontrado)
                lista_consultas_nutricionistas.pop(indice_encontrado)
                lista_consultas_datas.pop(indice_encontrado)
                lista_consultas_horarios.pop(indice_encontrado)
                lista_consultas_status.pop(indice_encontrado)
                print("Agendamento excluído permanentemente.")
            else:
                print("Opção inválida. Digite 1 para cancelar ou 2 para excluir.")

        elif opcao == "5":
            paciente = input("Nome do paciente : ").strip()
            nutricionista = input("Nome do nutricionista : ").strip()
            data = input("Data da consulta (DD/MM/AAAA): ").strip()
            horario = input("Horário da consulta (HH:MM): ").strip()

            consulta_encontrada = False

            for i in range(len(lista_consultas_status)):
                if (
                    lista_consultas_pacientes[i] == paciente
                    and lista_consultas_nutricionistas[i] == nutricionista
                    and lista_consultas_datas[i] == data
                    and lista_consultas_horarios[i] == horario
                    and lista_consultas_status[i] == STATUS_AGENDADA
                ):
                    consulta_encontrada = True
                    confirmar = input("Consulta encontrada. Deseja concluí-la? (sim/não): ").strip().lower()

                    if confirmar == "sim":
                        lista_consultas_status[i] = STATUS_REALIZADA
                        print("Consulta concluída com sucesso.")
                    else:
                        print("A consulta continua agendada.")

                    break

            if not consulta_encontrada:
                print("Consulta não encontrada ou não está mais agendada.")

        elif opcao == "6":
            # Recebe e valida a data para filtrar atendimentos concluídos.
            data_relatorio = input("Data do relatório (DD/MM/AAAA): ").strip()
            try:
                datetime.strptime(data_relatorio, "%d/%m/%Y")
            except ValueError:
                print("Data inválida. Use uma data válida no formato DD/MM/AAAA.")
            else:
                consultas_concluidas = 0
                print("\n--- RELATÓRIO DO DIA ---")

                # Lista somente as consultas concluídas na data escolhida.
                for indice in range(len(lista_consultas_status)):
                    if (
                        lista_consultas_datas[indice] == data_relatorio
                        and lista_consultas_status[indice] == STATUS_REALIZADA
                    ):
                        consultas_concluidas += 1
                        print(
                            f"{lista_consultas_horarios[indice]} - "
                            f"{lista_consultas_pacientes[indice]} | "
                            f"Nutricionista: "
                            f"{lista_consultas_nutricionistas[indice]} | "
                            f"R$ {VALOR_CONSULTA:.2f}"
                        )

                if consultas_concluidas == 0:
                    print("Nenhum atendimento concluído nessa data.")

                # Calcula o faturamento usando apenas atendimentos concluídos.
                faturamento_bruto = consultas_concluidas * VALOR_CONSULTA
                print(f"\nConsultas concluídas: {consultas_concluidas}")
                print(f"Faturamento bruto: R$ {faturamento_bruto:.2f}")
        else:
            print("Opção inválida. Escolha uma opção do menu.")


if __name__ == "__main__":
    main()
