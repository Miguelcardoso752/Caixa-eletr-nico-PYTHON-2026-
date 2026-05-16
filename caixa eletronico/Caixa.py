import time
import os
import random
 
# Contas pré-cadastradas de exemplo
CONTAS = {
    "1234": {"nome": "João Silva",  "cpf": "00000000001", "senha": "1111", "saldo": 2500.00, "extrato": []},
    "5678": {"nome": "Maria Souza", "cpf": "00000000002", "senha": "2222", "saldo": 800.50,  "extrato": []},
}
 
def limpar():
    os.system("cls" if os.name == "nt" else "clear")
 
def pausar():
    input("\nPressione ENTER para continuar...")
 
def cabecalho():
    print("=" * 38)
    print("           BANCO MASTER  ")
    print("=" * 38)
 
def registrar(conta, tipo, valor):
    from datetime import datetime
    hora = datetime.now().strftime("%d/%m %H:%M")
    conta["extrato"].append(f"{hora}  {tipo:<18} R$ {valor:>9.2f}")
 
def gerar_numero_conta():
    while True:
        numero = str(random.randint(1000, 9999))
        if numero not in CONTAS:
            return numero
 
# ── cadastro ───────────────────────────────────
 
def tela_cadastro():
    limpar()
    cabecalho()
    print("\n  📝 CRIAR NOVA CONTA\n")
 
    nome = input("  Seu nome completo: ").strip()
    if not nome or len(nome) < 3:
        print("  ❌ Nome inválido.")
        pausar()
        return
 
    cpf = input("  CPF (apenas números, 11 dígitos): ").strip()
    if not cpf.isdigit() or len(cpf) != 11:
        print("  ❌ CPF inválido. Digite os 11 dígitos.")
        pausar()
        return
 
    for c in CONTAS.values():
        if c.get("cpf") == cpf:
            print("  ❌ CPF já cadastrado no sistema.")
            pausar()
            return
 
    print("\n  Crie uma senha de 4 dígitos numéricos.")
    senha = input("  Senha: ").strip()
    if not senha.isdigit() or len(senha) != 4:
        print("  ❌ Senha inválida. Use exatamente 4 números.")
        pausar()
        return
 
    confirma = input("  Confirme a senha: ").strip()
    if senha != confirma:
        print("  ❌ As senhas não coincidem.")
        pausar()
        return
 
    print("\n  Depósito inicial (ENTER para R$ 0,00): R$ ", end="")
    entrada = input().strip()
    if entrada == "":
        saldo_inicial = 0.0
    else:
        try:
            saldo_inicial = float(entrada.replace(",", "."))
            if saldo_inicial < 0:
                raise ValueError
        except ValueError:
            print("  ❌ Valor inválido. Conta criada com saldo R$ 0,00.")
            saldo_inicial = 0.0
 
    numero = gerar_numero_conta()
 
    CONTAS[numero] = {
        "nome": nome,
        "cpf": cpf,
        "senha": senha,
        "saldo": saldo_inicial,
        "extrato": [],
    }
 
    if saldo_inicial > 0:
        registrar(CONTAS[numero], "Depósito inicial", saldo_inicial)
 
    limpar()
    cabecalho()
    print(f"""
  ✅ Conta criada com sucesso!
 
  ┌─────────────────────────────┐
  │  Titular : {nome:<19}│
  │  Conta   : {numero:<19}│
  │  Saldo   : R$ {saldo_inicial:<15.2f}│
  └─────────────────────────────┘
 
  ⚠️  Guarde bem seu número de conta: {numero}
""")
    pausar()
 
# ── login ──────────────────────────────────────
 
def tela_login():
    tentativas = 0
    while True:
        limpar()
        cabecalho()
        print()
        numero = input("  Número da conta (ou 'voltar'): ").strip()
        if numero.lower() == "voltar":
            return None
        if numero not in CONTAS:
            print("  ❌ Conta não encontrada.")
            pausar()
            continue
 
        senha = input("  Senha: ").strip()
        if CONTAS[numero]["senha"] != senha:
            tentativas += 1
            print(f"  ❌ Senha incorreta. (tentativa {tentativas}/3)")
            if tentativas >= 3:
                print("  🔒 Muitas tentativas. Aguarde 3 segundos...")
                time.sleep(3)
                tentativas = 0
            pausar()
            continue
 
        tentativas = 0
        return numero
 
# ── operações ──────────────────────────────────
 
def tela_saldo(conta):
    limpar()
    cabecalho()
    print(f"\n  💰 Saldo disponível:\n")
    print(f"      R$ {conta['saldo']:,.2f}\n")
    pausar()
 
def tela_saque(conta):
    limpar()
    cabecalho()
    print(f"\n  Saldo atual: R$ {conta['saldo']:,.2f}\n")
    entrada = input("  Valor do saque: R$ ").strip()
    try:
        valor = float(entrada.replace(",", "."))
    except ValueError:
        print("  ❌ Valor inválido.")
        pausar()
        return
 
    if valor <= 0:
        print("  ❌ Digite um valor positivo.")
        pausar()
        return
    if valor > conta["saldo"]:
        print("  ❌ Saldo insuficiente.")
        pausar()
        return
 
    conta["saldo"] -= valor
    registrar(conta, "Saque", -valor)
    print(f"\n  ✅ Saque de R$ {valor:,.2f} realizado!")
    print("     Retire o dinheiro abaixo. 💵")
    pausar()
 
def tela_deposito(conta):
    limpar()
    cabecalho()
    print()
    entrada = input("  Valor do depósito: R$ ").strip()
    try:
        valor = float(entrada.replace(",", "."))
    except ValueError:
        print("  ❌ Valor inválido.")
        pausar()
        return
 
    if valor <= 0:
        print("  ❌ Digite um valor positivo.")
        pausar()
        return
 
    conta["saldo"] += valor
    registrar(conta, "Depósito", valor)
    print(f"\n  ✅ Depósito de R$ {valor:,.2f} realizado!")
    pausar()
 
def tela_transferencia(numero_origem, conta_origem):
    limpar()
    cabecalho()
    print(f"\n  Saldo atual: R$ {conta_origem['saldo']:,.2f}\n")
    destino = input("  Número da conta destino: ").strip()
 
    if destino == numero_origem:
        print("  ❌ Não é possível transferir para a própria conta.")
        pausar()
        return
    if destino not in CONTAS:
        print("  ❌ Conta destino não encontrada.")
        pausar()
        return
 
    conta_destino = CONTAS[destino]
    print(f"  Destinatário: {conta_destino['nome']}")
    entrada = input("  Valor: R$ ").strip()
 
    try:
        valor = float(entrada.replace(",", "."))
    except ValueError:
        print("  ❌ Valor inválido.")
        pausar()
        return
 
    if valor <= 0:
        print("  ❌ Digite um valor positivo.")
        pausar()
        return
    if valor > conta_origem["saldo"]:
        print("  ❌ Saldo insuficiente.")
        pausar()
        return
 
    confirma = input(f"\n  Confirmar R$ {valor:,.2f} para {conta_destino['nome']}? (s/n): ").strip().lower()
    if confirma != "s":
        print("  Transferência cancelada.")
        pausar()
        return
 
    conta_origem["saldo"] -= valor
    conta_destino["saldo"] += valor
    registrar(conta_origem, "Transf. enviada", -valor)
    registrar(conta_destino, "Transf. recebida", valor)
    print(f"\n  ✅ Transferência realizada com sucesso!")
    pausar()
 
def tela_extrato(conta):
    limpar()
    cabecalho()
    print(f"\n  📄 Extrato — {conta['nome']}\n")
    if not conta["extrato"]:
        print("  Nenhuma movimentação registrada.")
    else:
        print(f"  {'Data/Hora':<12} {'Descrição':<18} {'Valor':>12}")
        print("  " + "-" * 44)
        for linha in conta["extrato"]:
            print(f"  {linha}")
    print(f"\n  {'Saldo atual:':<30} R$ {conta['saldo']:>9.2f}")
    pausar()
 
def tela_alterar_senha(conta):
    limpar()
    cabecalho()
    print()
    atual = input("  Senha atual: ").strip()
    if atual != conta["senha"]:
        print("  ❌ Senha incorreta.")
        pausar()
        return
 
    nova = input("  Nova senha (4 dígitos): ").strip()
    if not nova.isdigit() or len(nova) != 4:
        print("  ❌ Senha inválida. Use exatamente 4 números.")
        pausar()
        return
 
    confirma = input("  Confirme a nova senha: ").strip()
    if nova != confirma:
        print("  ❌ As senhas não coincidem.")
        pausar()
        return
 
    conta["senha"] = nova
    print("  ✅ Senha alterada com sucesso!")
    pausar()
 
def tela_meus_dados(numero, conta):
    limpar()
    cabecalho()
    print(f"\n  👤 MEUS DADOS\n")
    print(f"  Nome   : {conta['nome']}")
    print(f"  Conta  : {numero}")
    if "cpf" in conta:
        cpf = conta["cpf"]
        cpf_fmt = f"{cpf[:3]}.{cpf[3:6]}.{cpf[6:9]}-{cpf[9:]}"
        print(f"  CPF    : {cpf_fmt}")
    print(f"  Saldo  : R$ {conta['saldo']:,.2f}")
    pausar()
 
# ── menu principal ──────────────────────────────
 
def menu_principal(numero):
    conta = CONTAS[numero]
    while True:
        limpar()
        cabecalho()
        print(f"\n  Olá, {conta['nome'].split()[0]}! 👋\n")
        print("  [1] Consultar saldo")
        print("  [2] Saque")
        print("  [3] Depósito")
        print("  [4] Transferência")
        print("  [5] Extrato")
        print("  [6] Alterar senha")
        print("  [7] Meus dados")
        print("  [0] Sair\n")
        op = input("  Opção: ").strip()
 
        if op == "1":
            tela_saldo(conta)
        elif op == "2":
            tela_saque(conta)
        elif op == "3":
            tela_deposito(conta)
        elif op == "4":
            tela_transferencia(numero, conta)
        elif op == "5":
            tela_extrato(conta)
        elif op == "6":
            tela_alterar_senha(conta)
        elif op == "7":
            tela_meus_dados(numero, conta)
        elif op == "0":
            limpar()
            cabecalho()
            print("\n  Obrigado por usar o Banco Python!")
            print("  Até logo! 👋\n")
            time.sleep(1.5)
            break
        else:
            print("  Opção inválida.")
            pausar()
 
# ── tela inicial ───────────────────────────────
 
def tela_inicial():
    while True:
        limpar()
        cabecalho()
        print("""
  Bem-vindo! O que deseja fazer?
 
  [1] Entrar na minha conta
  [2] Criar nova conta
  [0] Sair
""")
        op = input("  Opção: ").strip()
 
        if op == "1":
            numero = tela_login()
            if numero:
                menu_principal(numero)
        elif op == "2":
            tela_cadastro()
        elif op == "0":
            limpar()
            cabecalho()
            print("\n  Sistema encerrado. Até mais!\n")
            break
        else:
            print("  Opção inválida.")
            pausar()
 
if __name__ == "__main__":
    tela_inicial()