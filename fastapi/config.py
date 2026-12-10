import os
from dataclasses import dataclass, field
from pathlib import Path

from dotenv import load_dotenv

# Carrega um .env da raiz do repositório, se existir, para que
# `cd fastapi && uvicorn main:app` (e `make run`) funcionem após `cp .env.example .env`,
# sem depender só do docker-compose. Variáveis já presentes no ambiente têm precedência
# (override=False), então CI, Docker e os testes não são afetados.
load_dotenv(Path(__file__).resolve().parents[1] / ".env")

# Valores de exemplo/placeholder (e o antigo default removido) que NÃO são segredos reais.
# Um `.env` copiado do `.env.example` e não editado cai aqui, e o boot falha: senão o achado
# Alto do pentest (segredo conhecido no repositório) reabriria pela porta dos fundos.
_SEGREDOS_PLACEHOLDER = frozenset(
    {
        "replace-with-a-random-secret",
        "local-development-only-secret-change-before-deploying",
        "changeme",
        "change-me",
        "secret",
    }
)


class ConfigError(RuntimeError):
    """Configuração obrigatória ausente: a API não deve subir."""


def _require_jwt_secret() -> str:
    """Lê JWT_SECRET_KEY do ambiente e falha o boot se ela faltar.

    TP5 — correção do achado Alto do pentest da equipe adversária (Teste 3,
    CWE-798/CWE-321): antes havia um segredo padrão fixo no código
    (`local-development-only-secret-change-before-deploying`). Como o JWT usa
    HS256 (chave simétrica), qualquer pessoa com acesso ao repositório podia
    assinar tokens válidos para qualquer usuário num deploy que não
    sobrescrevesse a variável. Agora não existe segredo padrão: cada ambiente
    gera o seu (ex.: `openssl rand -hex 32`) e a API recusa iniciar sem ele.
    """
    secret = os.getenv("JWT_SECRET_KEY", "").strip()
    if not secret:
        raise ConfigError(
            "JWT_SECRET_KEY não está definida. Gere uma chave aleatória "
            "(ex.: `openssl rand -hex 32`) e exporte-a antes de iniciar a API. "
            "Não há segredo padrão no código: a API não sobe sem essa variável."
        )
    if secret.lower() in _SEGREDOS_PLACEHOLDER:
        raise ConfigError(
            f"JWT_SECRET_KEY está com um valor de exemplo ({secret!r}), não um segredo real. "
            "Gere uma chave aleatória (ex.: `openssl rand -hex 32`) e use-a: um segredo "
            "conhecido no repositório reabriria o achado Alto do pentest."
        )
    return secret


def _load_allowed_origins() -> tuple[str, ...]:
    raw = os.getenv("ALLOWED_ORIGINS", "http://localhost:3000")
    return tuple(origin.strip() for origin in raw.split(",") if origin.strip())


def _docs_enabled() -> bool:
    """Expõe /docs e /openapi.json apenas quando DOCS_ENABLED=1 (padrão).

    TP5 — mitigação do achado Baixo do pentest (Teste 6, exposição da
    documentação). A documentação interativa continua ligada por padrão (demo e
    testes), mas um deploy de produção pode fechá-la com `DOCS_ENABLED=0`, sem
    expor o mapa da API em `/openapi.json`.
    """
    return os.getenv("DOCS_ENABLED", "1") == "1"


@dataclass(frozen=True, slots=True)
class Settings:
    app_name: str = "Secure Support Agent Lab"
    app_version: str = "0.5.0"

    # TP3: as credenciais deixaram de ficar em código. Os usuários vivem na tabela
    # `users` do database.db, com senha em hash PBKDF2 (security/passwords.py).

    jwt_algorithm: str = "HS256"
    jwt_access_token_expire_minutes: int = 30
    # Sem default: lido do ambiente, e o boot falha se a variável não existir.
    jwt_secret_key: str = field(default_factory=_require_jwt_secret)

    allowed_origins: tuple[str, ...] = field(default_factory=_load_allowed_origins)
    docs_enabled: bool = field(default_factory=_docs_enabled)
    auth_rate_limit: str = "10/minute"


settings = Settings()
