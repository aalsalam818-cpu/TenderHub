"""Create or adopt the initial TenderHub admin schema safely.

This revision is also used to baseline databases created by the legacy
SQLite startup initializer. Existing tables and rows must never be dropped.
"""
from alembic import op
import sqlalchemy as sa

revision = "0001_admin_schema"
down_revision = None
branch_labels = None
depends_on = None


def _inspector():
    return sa.inspect(op.get_bind())


def _has_table(name):
    return _inspector().has_table(name)


def upgrade():
    # Fresh installations get the same schema as the legacy initializer.
    # Existing installations keep their tables and data; only missing
    # compatibility pieces are added.
    if not _has_table("users"):
        op.create_table(
            "users",
            sa.Column("id", sa.Integer(), primary_key=True),
            sa.Column("email", sa.String(length=320), nullable=False),
            sa.Column("password_hash", sa.Text(), nullable=False),
            sa.Column("role", sa.String(length=32), nullable=False),
            sa.Column("active", sa.Boolean(), server_default=sa.true(), nullable=False),
            sa.Column("must_change_password", sa.Boolean(), server_default=sa.false(), nullable=False),
            sa.Column("created_at", sa.String(length=40), nullable=False),
            sa.CheckConstraint(
                "role IN ('owner','administrator','source_manager','tender_reviewer','support','auditor')",
                name="ck_users_role",
            ),
        )
    user_columns = {column["name"] for column in _inspector().get_columns("users")}
    if "must_change_password" not in user_columns:
        op.add_column(
            "users",
            sa.Column("must_change_password", sa.Boolean(), server_default=sa.false(), nullable=False),
        )

    if not _has_table("audit_log"):
        op.create_table(
            "audit_log",
            sa.Column("id", sa.Integer(), primary_key=True),
            sa.Column("actor_id", sa.Integer(), sa.ForeignKey("users.id"), nullable=True),
            sa.Column("action", sa.String(length=160), nullable=False),
            sa.Column("target", sa.String(length=500), nullable=False),
            sa.Column("outcome", sa.String(length=40), nullable=False),
            sa.Column("created_at", sa.String(length=40), nullable=False),
        )

    if not _has_table("sources"):
        op.create_table(
            "sources",
            sa.Column("id", sa.Integer(), primary_key=True),
            sa.Column("name", sa.String(length=160), nullable=False),
            sa.Column("country", sa.String(length=100), nullable=False),
            sa.Column("url", sa.String(length=1000), nullable=False, unique=True),
            sa.Column("enabled", sa.Boolean(), server_default=sa.true(), nullable=False),
            sa.Column("reliability", sa.String(length=20), server_default="unverified", nullable=False),
            sa.Column("created_at", sa.String(length=40), nullable=False),
            sa.Column("updated_at", sa.String(length=40), nullable=False),
            sa.CheckConstraint(
                "reliability IN ('unverified','verified','degraded','blocked')",
                name="ck_sources_reliability",
            ),
        )

    if not _has_table("tender_review_queue"):
        op.create_table(
            "tender_review_queue",
            sa.Column("id", sa.Integer(), primary_key=True),
            sa.Column("source_id", sa.Integer(), sa.ForeignKey("sources.id"), nullable=True),
            sa.Column("title", sa.String(length=500), nullable=False),
            sa.Column("country", sa.String(length=100), nullable=False),
            sa.Column("source_url", sa.String(length=1000), nullable=False),
            sa.Column("published_at", sa.String(length=40), nullable=True),
            sa.Column("review_status", sa.String(length=20), server_default="pending", nullable=False),
            sa.Column("reviewer_note", sa.Text(), server_default="", nullable=False),
            sa.Column("created_at", sa.String(length=40), nullable=False),
            sa.Column("updated_at", sa.String(length=40), nullable=False),
            sa.CheckConstraint(
                "review_status IN ('pending','approved','rejected','quarantined')",
                name="ck_tender_review_status",
            ),
        )

    # Case-insensitive uniqueness matches the legacy SQLite email behavior.
    index_names = {index["name"] for index in _inspector().get_indexes("users")}
    if "uq_users_email_lower" not in index_names:
        op.create_index("uq_users_email_lower", "users", [sa.text("lower(email)")], unique=True)


def downgrade():
    # This is a baseline/adoption migration. Dropping its tables could erase
    # pre-existing user, audit, source, or tender data, so downgrade is
    # intentionally non-destructive. Future changes should use additive
    # forward migrations with explicit backup/restore procedures.
    pass
