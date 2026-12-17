"""Add server-managed JWT token versions for immediate session revocation."""
from alembic import op
import sqlalchemy as sa

revision = "0002_user_token_version"
down_revision = "0001_admin_schema"
branch_labels = None
depends_on = None


def upgrade():
    columns = {column["name"] for column in sa.inspect(op.get_bind()).get_columns("users")}
    if "token_version" not in columns:
        op.add_column(
            "users",
            sa.Column("token_version", sa.Integer(), nullable=False, server_default="0"),
        )


def downgrade():
    # Keep the security state intact; do not remove a column from live user data.
    pass
