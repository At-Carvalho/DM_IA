
from app.database.connection import verify_connection


def main():
    print("Testando conexao com PostgreSQL...")

    try:
        verify_connection()
        print("Conexao estabelecida com sucesso!")
    except Exception as error:
        print("Falha ao conectar com o banco de dados.")
        print(f"Erro: {error}")


if __name__ == "__main__":
    main()
