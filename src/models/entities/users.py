from sqlalchemy import Table 
from src.models.settings.metadata import metadata

users = Table(
    "users",
    metadata,
    Column("id", Integer, primary_key=True),
    Column("user_name", String(50), nullable=True),
    Column("age", Integer),
    Column("uf", String)
)