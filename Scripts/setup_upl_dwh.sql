-- Creation de la base de donnees UPL_DWH (LAB-01)
IF DB_ID(N'UPL_DWH') IS NULL
BEGIN
    CREATE DATABASE [UPL_DWH];
END
GO

USE [UPL_DWH];
GO

SELECT name, state_desc
FROM sys.databases
WHERE name = N'UPL_DWH';
GO

SELECT name, is_disabled, default_database_name
FROM sys.sql_logins
WHERE name = N'upl_etl';
GO

IF NOT EXISTS (SELECT 1 FROM sys.database_principals WHERE name = N'upl_etl')
BEGIN
    CREATE USER [upl_etl] FOR LOGIN [upl_etl];
END
GO

ALTER ROLE [db_datareader] ADD MEMBER [upl_etl];
ALTER ROLE [db_datawriter] ADD MEMBER [upl_etl];
ALTER ROLE [db_ddladmin] ADD MEMBER [upl_etl];
GO
