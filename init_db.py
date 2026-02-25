import asyncio
from motor.motor_asyncio import AsyncIOMotorClient
from app.core.security import gerar_hash_senha
from datetime import datetime

MONGO_URL = "mongodb://localhost:27017"
DB_NAME = "escola"


async def criar_usuario(db, username: str, password: str, email: str, full_name: str, role: str = "user", is_active: bool = True):
    """Cria um usuário no banco, verificando se já existe."""
    existing = await db.usuarios.find_one({"username": username})

    if existing:
        print(f"⚠️  Usuário '{username}' já existe.")
        return

    usuario = {
        "username": username,
        "email": email,
        "full_name": full_name,
        "hashed_password": gerar_hash_senha(password),
        "role": role,
        "is_active": is_active,
        "created_at": datetime.utcnow()
    }

    await db.usuarios.insert_one(usuario)
    status = "✅ ativo" if is_active else "⏳ aguardando aprovação"
    print(f"✅ Usuário '{username}' criado com sucesso! [{role}] [{status}]")


async def listar_usuarios(db):
    """Lista todos os usuários cadastrados."""
    usuarios = await db.usuarios.find({}, {"hashed_password": 0}).to_list(length=100)

    if not usuarios:
        print("Nenhum usuário cadastrado.")
        return

    print(f"\n{'='*55}")
    print(f"{'USERNAME':<15} {'ROLE':<8} {'ATIVO':<8} {'NOME'}")
    print(f"{'='*55}")
    for u in usuarios:
        ativo = "✅ Sim" if u.get("is_active") else "❌ Não"
        print(f"{u['username']:<15} {u.get('role','user'):<8} {ativo:<8} {u.get('full_name','')}")
    print(f"{'='*55}\n")


async def menu():
    client = AsyncIOMotorClient(MONGO_URL)
    db = client[DB_NAME]

    while True:
        print("\n===== Gestão de Usuários =====")
        print("1. Criar usuário ADMIN")
        print("2. Criar usuário COMUM (ativo)")
        print("3. Criar usuário COMUM (pendente de aprovação)")
        print("4. Listar usuários")
        print("0. Sair")
        opcao = input("\nEscolha uma opção: ").strip()

        if opcao == "0":
            print("Saindo...")
            break

        elif opcao in ("1", "2", "3"):
            username  = input("Username: ").strip()
            password  = input("Senha: ").strip()
            email     = input("Email: ").strip()
            full_name = input("Nome completo: ").strip()

            if opcao == "1":
                await criar_usuario(db, username, password, email, full_name, role="admin", is_active=True)
            elif opcao == "2":
                await criar_usuario(db, username, password, email, full_name, role="user", is_active=True)
            elif opcao == "3":
                await criar_usuario(db, username, password, email, full_name, role="user", is_active=False)

        elif opcao == "4":
            await listar_usuarios(db)

        else:
            print("❌ Opção inválida.")

    client.close()


if __name__ == "__main__":
    asyncio.run(menu())