from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

revision = '0001_init'
down_revision = None

def upgrade() -> None:
    op.execute("CREATE SCHEMA IF NOT EXISTS pii;")
    op.execute("CREATE SCHEMA IF NOT EXISTS metrics;")
    op.execute("CREATE SCHEMA IF NOT EXISTS nutrition;")
    op.execute("CREATE SCHEMA IF NOT EXISTS reports;")
    op.execute("CREATE SCHEMA IF NOT EXISTS audit;")

    op.create_table(
        'users',
        sa.Column('id', postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column('email', sa.String(255), nullable=False, unique=True),
        sa.Column('created_at', sa.DateTime(timezone=True), nullable=False, server_default=sa.text('now()')),
        schema='pii'
    )

    op.create_table(
        'metric_points',
        sa.Column('user_id', postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column('metric_type', sa.String(64), nullable=False),
        sa.Column('ts', sa.DateTime(timezone=True), nullable=False),
        sa.Column('value', sa.Float, nullable=False),
        sa.Column('unit', sa.String(16), nullable=False),
        sa.Column('source', sa.String(32)),
        sa.Column('meta', postgresql.JSONB),
        sa.PrimaryKeyConstraint('user_id','metric_type','ts'),
        schema='metrics'
    )
    op.execute("SELECT create_hypertable('metrics.metric_points', by_range('ts'), if_not_exists => TRUE);")

def downgrade() -> None:
    op.drop_table('metric_points', schema='metrics')
    op.drop_table('users', schema='pii')
    op.execute("DROP SCHEMA IF EXISTS audit CASCADE;")
    op.execute("DROP SCHEMA IF EXISTS reports CASCADE;")
    op.execute("DROP SCHEMA IF EXISTS nutrition CASCADE;")
    op.execute("DROP SCHEMA IF EXISTS metrics CASCADE;")
    op.execute("DROP SCHEMA IF EXISTS pii CASCADE;")
