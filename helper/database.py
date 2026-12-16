"""SQLite database connection management."""

import sqlite3
import os
from pathlib import Path
from typing import Optional, Union


class Database:
	"""Open a SQLite database when initialized and provide setup helpers."""

	def __init__(self, database_path: Union[str, Path] = "jamband.db") -> None:
		ENV = os.getenv("ENV", "prod")
		self.database_path = Path(database_path) if ENV == "prod" else Path("jamband-dev.db")
		self.database_path.parent.mkdir(parents=True, exist_ok=True)
		self.connection: Optional[sqlite3.Connection] = None
		self.setup()

	def setup(self) -> sqlite3.Connection:
		"""Create the database file and return its open connection."""
		if self.connection is None:
			self.connection = sqlite3.connect(self.database_path)
			self.connection.row_factory = sqlite3.Row
		return self.connection

	def close(self) -> None:
		"""Close the connection if it is open."""
		if self.connection is not None:
			self.connection.close()
			self.connection = None

	def __enter__(self) -> "Database":
		self.setup()
		return self

	def __exit__(self, exc_type, exc_value, traceback) -> None:
		if exc_type is not None:
			self.connection.rollback()
		else:
			self.connection.commit()
		self.close()

