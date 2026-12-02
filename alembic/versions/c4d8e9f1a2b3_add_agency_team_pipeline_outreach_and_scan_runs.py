"""add agency team pipeline outreach and scan_runs

Revision ID: c4d8e9f1a2b3
Revises: 26fbbbaef957
Create Date: 2026-12-03 02:11:00.000000

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = "c4d8e9f1a2b3"
down_revision: Union[str, Sequence[str], None] = "26fbbbaef957"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def _leads_before_agency() -> sa.Table:
    metadata = sa.MetaData()
    table = sa.Table(
        "leads",
        metadata,
        sa.Column("id", sa.Integer(), autoincrement=True, nullable=False),
        sa.Column("title", sa.String(length=255), nullable=False),
        sa.Column("url", sa.String(length=255), nullable=False),
        sa.Column("source", sa.String(length=255), nullable=False),
        sa.Column("tech_stack", sa.JSON(), nullable=False),
        sa.Column("comfort_score", sa.Integer(), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("author", sa.String(length=255), nullable=True),
        sa.PrimaryKeyConstraint("id"),
    )
    sa.Index("ix_leads_id", table.c.id)
    sa.Index("ix_leads_source", table.c.source)
    sa.Index("ix_leads_url", table.c.url, unique=True)
    return table


def _leads_with_agency() -> sa.Table:
    metadata = sa.MetaData()
    table = sa.Table(
        "leads",
        metadata,
        sa.Column("id", sa.Integer(), autoincrement=True, nullable=False),
        sa.Column("title", sa.String(length=255), nullable=False),
        sa.Column("url", sa.String(length=255), nullable=False),
        sa.Column("source", sa.String(length=255), nullable=False),
        sa.Column("tech_stack", sa.JSON(), nullable=False),
        sa.Column("comfort_score", sa.Integer(), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("author", sa.String(length=255), nullable=True),
        sa.Column("category", sa.String(length=32), server_default="ai_dev", nullable=False),
        sa.Column("confidence_tier", sa.String(length=32), server_default="medium_fit", nullable=False),
        sa.Column("score_rationale", sa.JSON(), server_default="[]", nullable=False),
        sa.Column("status", sa.String(length=32), server_default="new", nullable=False),
        sa.Column("assigned_to_id", sa.Integer(), nullable=True),
        sa.Column("estimated_value", sa.Integer(), nullable=True),
        sa.Column("notes", sa.Text(), nullable=True),
        sa.Column("contact_email", sa.String(length=255), nullable=True),
        sa.Column("email_source", sa.String(length=64), nullable=True),
        sa.Column("mx_verified", sa.Boolean(), server_default="0", nullable=False),
        sa.Column("mx_checked_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=True),
        sa.ForeignKeyConstraint(
            ["assigned_to_id"],
            ["team_members.id"],
            name="fk_leads_assigned_to_id_team_members",
            ondelete="SET NULL",
        ),
        sa.PrimaryKeyConstraint("id"),
    )
    sa.Index("ix_leads_id", table.c.id)
    sa.Index("ix_leads_source", table.c.source)
    sa.Index("ix_leads_url", table.c.url, unique=True)
    sa.Index("ix_leads_status", table.c.status)
    sa.Index("ix_leads_assigned_to_id", table.c.assigned_to_id)
    return table


def upgrade() -> None:
    """Upgrade schema."""
    op.create_table(
        "team_members",
        sa.Column("id", sa.Integer(), autoincrement=True, nullable=False),
        sa.Column("name", sa.String(length=80), nullable=False),
        sa.Column("role", sa.String(length=80), nullable=False),
        sa.Column("specialty", sa.String(length=32), nullable=False),
        sa.Column("initials", sa.String(length=4), nullable=False),
        sa.Column("avatar_color", sa.String(length=24), nullable=False),
        sa.Column("is_active", sa.Boolean(), server_default="1", nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.PrimaryKeyConstraint("id", name=op.f("pk_team_members")),
        sa.UniqueConstraint("name", name=op.f("uq_team_members_name")),
    )

    with op.batch_alter_table("leads", schema=None, copy_from=_leads_before_agency()) as batch_op:
        batch_op.add_column(sa.Column("category", sa.String(length=32), server_default="ai_dev", nullable=False))
        batch_op.add_column(sa.Column("confidence_tier", sa.String(length=32), server_default="medium_fit", nullable=False))
        batch_op.add_column(sa.Column("score_rationale", sa.JSON(), nullable=False, server_default="[]"))
        batch_op.add_column(sa.Column("status", sa.String(length=32), server_default="new", nullable=False))
        batch_op.add_column(sa.Column("assigned_to_id", sa.Integer(), nullable=True))
        batch_op.add_column(sa.Column("estimated_value", sa.Integer(), nullable=True))
        batch_op.add_column(sa.Column("notes", sa.Text(), nullable=True))
        batch_op.add_column(sa.Column("contact_email", sa.String(length=255), nullable=True))
        batch_op.add_column(sa.Column("email_source", sa.String(length=64), nullable=True))
        batch_op.add_column(sa.Column("mx_verified", sa.Boolean(), server_default="0", nullable=False))
        batch_op.add_column(sa.Column("mx_checked_at", sa.DateTime(timezone=True), nullable=True))
        batch_op.add_column(sa.Column("updated_at", sa.DateTime(timezone=True), nullable=True))
        batch_op.create_index(batch_op.f("ix_leads_status"), ["status"], unique=False)
        batch_op.create_index(batch_op.f("ix_leads_assigned_to_id"), ["assigned_to_id"], unique=False)
        batch_op.create_foreign_key(
            batch_op.f("fk_leads_assigned_to_id_team_members"),
            "team_members",
            ["assigned_to_id"],
            ["id"],
            ondelete="SET NULL",
        )

    op.create_table(
        "outreach_logs",
        sa.Column("id", sa.Integer(), autoincrement=True, nullable=False),
        sa.Column("lead_id", sa.Integer(), nullable=False),
        sa.Column("member_id", sa.Integer(), nullable=True),
        sa.Column("step_number", sa.Integer(), nullable=False),
        sa.Column("channel", sa.String(length=32), nullable=False),
        sa.Column("subject", sa.String(length=255), nullable=False),
        sa.Column("body", sa.Text(), nullable=False),
        sa.Column("status", sa.String(length=32), nullable=False),
        sa.Column("sent_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("replied_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.ForeignKeyConstraint(["lead_id"], ["leads.id"], name=op.f("fk_outreach_logs_lead_id_leads"), ondelete="CASCADE"),
        sa.ForeignKeyConstraint(
            ["member_id"], ["team_members.id"], name=op.f("fk_outreach_logs_member_id_team_members"), ondelete="SET NULL"
        ),
        sa.PrimaryKeyConstraint("id", name=op.f("pk_outreach_logs")),
    )
    op.create_index(op.f("ix_outreach_logs_lead_id"), "outreach_logs", ["lead_id"], unique=False)
    op.create_index(op.f("ix_outreach_logs_status"), "outreach_logs", ["status"], unique=False)

    op.create_table(
        "scan_runs",
        sa.Column("id", sa.Integer(), autoincrement=True, nullable=False),
        sa.Column("source", sa.String(length=64), nullable=False),
        sa.Column("keyword", sa.String(length=80), nullable=False),
        sa.Column("status", sa.String(length=32), nullable=False),
        sa.Column("fetched_count", sa.Integer(), nullable=False),
        sa.Column("saved_count", sa.Integer(), nullable=False),
        sa.Column("skipped_count", sa.Integer(), nullable=False),
        sa.Column("error_type", sa.String(length=80), nullable=True),
        sa.Column("started_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("finished_at", sa.DateTime(timezone=True), nullable=True),
        sa.PrimaryKeyConstraint("id", name=op.f("pk_scan_runs")),
    )
    op.create_index(op.f("ix_scan_runs_source"), "scan_runs", ["source"], unique=False)


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_index(op.f("ix_scan_runs_source"), table_name="scan_runs")
    op.drop_table("scan_runs")

    op.drop_index(op.f("ix_outreach_logs_status"), table_name="outreach_logs")
    op.drop_index(op.f("ix_outreach_logs_lead_id"), table_name="outreach_logs")
    op.drop_table("outreach_logs")

    with op.batch_alter_table("leads", schema=None, copy_from=_leads_with_agency()) as batch_op:
        batch_op.drop_constraint(batch_op.f("fk_leads_assigned_to_id_team_members"), type_="foreignkey")
        batch_op.drop_index(batch_op.f("ix_leads_assigned_to_id"))
        batch_op.drop_index(batch_op.f("ix_leads_status"))
        batch_op.drop_column("updated_at")
        batch_op.drop_column("mx_checked_at")
        batch_op.drop_column("mx_verified")
        batch_op.drop_column("email_source")
        batch_op.drop_column("contact_email")
        batch_op.drop_column("notes")
        batch_op.drop_column("estimated_value")
        batch_op.drop_column("assigned_to_id")
        batch_op.drop_column("status")
        batch_op.drop_column("score_rationale")
        batch_op.drop_column("confidence_tier")
        batch_op.drop_column("category")

    op.drop_table("team_members")
