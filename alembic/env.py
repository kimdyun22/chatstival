import os
import sys
from logging.config import fileConfig

from sqlalchemy import engine_from_config, pool
from alembic import context

# 이 설정 객체는 alembic.ini를 읽습니다.
config = context.config

# 로깅 설정 (alembic.ini 사용)
if config.config_file_name is not None:
    fileConfig(config.config_file_name)

# ----- 프로젝트 패스 추가 (/app 기준) -----
# /app/alembic/env.py 기준 상위 폴더(/app)를 sys.path에 추가
base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if base_dir not in sys.path:
    sys.path.append(base_dir)

# ----- 모델 메타데이터 불러오기 -----
# 반드시 app.db.session.Base 와 app.models 를 임포트해야 자동 생성이 됩니다.
from app.db.session import Base  # declarative_base()
from app import models  # noqa: F401  (user, festival, feedback 등 모델들이 내부에서 import되어야 함)

target_metadata = Base.metadata


def get_url_from_env_or_ini() -> str:
    """환경변수 DATABASE_URL을 우선 사용하고, 없으면 alembic.ini의 sqlalchemy.url 사용."""
    url = os.getenv("DATABASE_URL")
    if url:
        return url

    # alembic.ini의 sqlalchemy.url 읽기 (없을 수 있으니 기본값 빈 문자열)
    ini_url = config.get_main_option("sqlalchemy.url", "").strip()
    if not ini_url:
        raise RuntimeError(
            "DATABASE_URL 환경변수도 없고, alembic.ini의 sqlalchemy.url도 비어 있습니다."
        )
    return ini_url


def run_migrations_offline() -> None:
    """오프라인 모드: DB 연결 없이 SQL 생성."""
    url = get_url_from_env_or_ini()
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        compare_type=True,
        dialect_opts={"paramstyle": "named"},
    )

    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online() -> None:
    """온라인 모드: 실제 DB에 접속해 마이그레이션 적용."""
    url = get_url_from_env_or_ini()

    # alembic.ini의 설정 대신 환경변수 URL을 명시적으로 주입
    connectable = engine_from_config(
        {"sqlalchemy.url": url},
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )

    with connectable.connect() as connection:
        context.configure(
            connection=connection,
            target_metadata=target_metadata,
            compare_type=True,
        )

        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
