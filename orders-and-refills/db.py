"""Shared connection. Set DATABASE_URL to use a different Postgres."""

import os

import psycopg2

DATABASE_URL = os.environ.get(
    "DATABASE_URL", "postgresql://postgres:pg@127.0.0.1:5433/postgres"
)


def connect():
    return psycopg2.connect(DATABASE_URL)
