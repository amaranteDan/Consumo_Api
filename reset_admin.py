import asyncio
import bcrypt
from motor.motor_asyncio import AsyncIOMotorClient
from datetime import datetime

async def reset_admin():
    client = AsyncIOMotorClient("mongodb://localhost:27017")
    db = client.escola
    
    # Nova senha que vamos definir
    nova_senha = "root_admin"
    
    # Gerar hash usando bcrypt puro (o mesmo que a API agora usa)
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(nova_senha.encode("utf-8"), salt).decode("utf-8")
    
    # Atualiza ou cria o admin
    await db.usuarios.update_one(
        {"username": "admin"},
        {
            "$set": {
                "email": "admin@escola.com",
                "full_name": "Administrador do Sistema",
                "hashed_password": hashed,
                "role": "admin",
                "is_active": True,
                "updated_at": datetime.utcnow()
            }
        },
        upsert=True
    )
    print(f"✅ Senha do usuário 'admin' resetada para: {nova_senha}")
    client.close()

if __name__ == "__main__":
    asyncio.run(reset_admin())