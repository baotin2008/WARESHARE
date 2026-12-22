-- Local infrastructure account. DDL and test creation are reserved for wareshare_migrate.
\getenv app_password APP_DB_PASSWORD
CREATE ROLE wareshare_web LOGIN NOSUPERUSER NOCREATEDB PASSWORD :'app_password';
GRANT CONNECT ON DATABASE wareshare TO wareshare_web;
