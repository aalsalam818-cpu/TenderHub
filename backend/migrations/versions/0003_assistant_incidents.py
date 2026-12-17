"""Create the owner assistant incident and suggested-remediation ledger."""
from alembic import op
import sqlalchemy as sa

revision = "0003_assistant_incidents"
down_revision = "0002_user_token_version"
branch_labels = None
depends_on = None


def upgrade():
    if not sa.inspect(op.get_bind()).has_table("assistant_incidents"):
        op.create_table(
            "assistant_incidents",
            sa.Column("id", sa.Integer(), primary_key=True),
            sa.Column("severity", sa.String(length=16), nullable=False),
            sa.Column("status", sa.String(length=20), server_default="open", nullable=False),
            sa.Column("title", sa.String(length=200), nullable=False),
            sa.Column("summary", sa.Text(), nullable=False),
            sa.Column("suggested_action", sa.Text(), server_default="", nullable=False),
            sa.Column("approval_required", sa.Boolean(), server_default=sa.true(), nullable=False),
            sa.Column("created_by", sa.Integer(), sa.ForeignKey("users.id"), nullable=True),
            sa.Column("created_at", sa.String(length=40), nullable=False),
            sa.Column("updated_at", sa.String(length=40), nullable=False),
            sa.CheckConstraint(
                "severity IN ('info','warning','critical')",
                name="ck_assistant_incidents_severity",
            ),
            sa.CheckConstraint(
                "status IN ('open','acknowledged','resolved')",
                name="ck_assistant_incidents_status",
            ),
        )


def downgrade():
    # Incident history is operational evidence; never delete it automatically.
    pass
