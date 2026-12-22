-- Run once with psql as the DB owner on an EMPTY, dedicated PostgreSQL 17 database.
-- Choose the intended DB with psql -d before running. No passwords in SQL/history.
\set ON_ERROR_STOP on
BEGIN;
DO $$
BEGIN
  IF current_setting('server_version_num')::int / 10000 <> 17
     OR EXISTS (SELECT FROM pg_tables WHERE schemaname='public') THEN
    RAISE EXCEPTION 'Expected a fresh PostgreSQL 17 database';
  END IF;
END $$;
CREATE ROLE wareshare_migrate LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOREPLICATION NOBYPASSRLS;
CREATE ROLE wareshare_web LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOREPLICATION NOBYPASSRLS;
SELECT format('REVOKE ALL ON DATABASE %I FROM PUBLIC', current_database()) \gexec
SELECT format('GRANT CONNECT ON DATABASE %I TO wareshare_migrate, wareshare_web', current_database()) \gexec
REVOKE ALL ON SCHEMA public FROM PUBLIC;
GRANT USAGE, CREATE ON SCHEMA public TO wareshare_migrate;
GRANT USAGE ON SCHEMA public TO wareshare_web;
COMMIT;
-- Now run the two interactive \password commands in the guide, separately.
