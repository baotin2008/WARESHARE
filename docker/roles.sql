\set ON_ERROR_STOP on
\getenv ddl_password MIGRATION_PASSWORD
SELECT 'CREATE ROLE wareshare_migrate LOGIN NOSUPERUSER CREATEDB' WHERE NOT EXISTS (SELECT FROM pg_roles WHERE rolname='wareshare_migrate') \gexec
ALTER ROLE wareshare_migrate PASSWORD :'ddl_password';
ALTER ROLE wareshare_web NOCREATEDB NOSUPERUSER;
GRANT CONNECT ON DATABASE wareshare TO wareshare_migrate;
GRANT USAGE, CREATE ON SCHEMA public TO wareshare_migrate;
ALTER DEFAULT PRIVILEGES FOR ROLE wareshare_migrate IN SCHEMA public GRANT SELECT, INSERT, UPDATE ON TABLES TO wareshare_web;
ALTER DEFAULT PRIVILEGES FOR ROLE wareshare_migrate IN SCHEMA public GRANT USAGE ON SEQUENCES TO wareshare_web;
