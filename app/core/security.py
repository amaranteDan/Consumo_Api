import bcrypt

def gerar_hash_senha(password: str) -> str:
    salt = bcrypt.gensalt()
    return bcrypt.hashpw(password.encode("utf-8"), salt).decode("utf-8")

def verificar_senha(password_plana: str, password_hashed: str) -> bool:
    return bcrypt.checkpw(
        password_plana.encode("utf-8"),
        password_hashed.encode("utf-8")
    )