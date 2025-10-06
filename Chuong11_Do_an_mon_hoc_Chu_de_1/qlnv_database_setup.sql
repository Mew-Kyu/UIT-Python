-- QLNV Database Setup Script for SQL Server
-- Run this script in SQL Server Management Studio or sqlcmd

-- Create database
IF NOT EXISTS (SELECT name FROM sys.databases WHERE name = 'QLNV_DB')
BEGIN
    CREATE DATABASE QLNV_DB;
END
GO

USE QLNV_DB;
GO

-- Create employees table
IF NOT EXISTS (SELECT * FROM sysobjects WHERE name='employees' AND xtype='U')
BEGIN
    CREATE TABLE employees (
        id INT PRIMARY KEY IDENTITY(1,1),
        ho_ten NVARCHAR(100) NOT NULL,
        loai NVARCHAR(10) NOT NULL CHECK (loai IN ('vp','bh','ql')),
        luong_cb BIGINT NOT NULL,
        so_ng INT NULL,
        so_sp INT NULL,
        he_so_ql DECIMAL(5,2) NULL,
        luong_ht BIGINT DEFAULT 0,
        thuong BIGINT DEFAULT 0,
        updated_at DATETIME2 DEFAULT GETDATE()
    );
END
GO

-- Create users table
IF NOT EXISTS (SELECT * FROM sysobjects WHERE name='users' AND xtype='U')
BEGIN
    CREATE TABLE users (
        id INT PRIMARY KEY IDENTITY(1,1),
        username NVARCHAR(50) UNIQUE NOT NULL,
        password NVARCHAR(100) NOT NULL,
        role NVARCHAR(20) NOT NULL CHECK (role IN ('admin', 'user'))
    );
END
GO

-- Insert sample users
IF NOT EXISTS (SELECT * FROM users WHERE username = 'admin')
BEGIN
    INSERT INTO users (username, password, role) VALUES
    ('admin', 'admin123', 'admin'),
    ('user1', 'user123', 'user'),
    ('user2', 'user456', 'user');
END
GO

-- Insert sample employees
IF NOT EXISTS (SELECT * FROM employees WHERE id = 101)
BEGIN
    SET IDENTITY_INSERT employees ON;

    INSERT INTO employees (id, ho_ten, loai, luong_cb, so_ng, so_sp, he_so_ql) VALUES
    (101, N'Nguyen Van A', 'vp', 6000000, 22, NULL, NULL),
    (102, N'Nguyen Van B', 'bh', 7000000, NULL, 250, NULL),
    (103, N'Nguyen Van C', 'vp', 5000000, 18, NULL, NULL),
    (104, N'Nguyen Van D', 'ql', 12000000, NULL, NULL, 2.2),
    (105, N'Le Thi E', 'bh', 6500000, NULL, 280, NULL);

    SET IDENTITY_INSERT employees OFF;
END
GO

-- Create stored procedures for common operations

-- Procedure to get all employees
CREATE OR ALTER PROCEDURE GetAllEmployees
AS
BEGIN
    SELECT * FROM employees ORDER BY id;
END
GO

-- Procedure to update employee salary
CREATE OR ALTER PROCEDURE UpdateEmployeeSalary
    @id INT,
    @luong_ht BIGINT
AS
BEGIN
    UPDATE employees
    SET luong_ht = @luong_ht, updated_at = GETDATE()
    WHERE id = @id;
END
GO

-- Procedure to update employee bonus
CREATE OR ALTER PROCEDURE UpdateEmployeeBonus
    @id INT,
    @thuong BIGINT
AS
BEGIN
    UPDATE employees
    SET thuong = @thuong, updated_at = GETDATE()
    WHERE id = @id;
END
GO

-- Procedure to reset all bonuses
CREATE OR ALTER PROCEDURE ResetAllBonuses
AS
BEGIN
    UPDATE employees
    SET thuong = 0, updated_at = GETDATE();
END
GO

-- Procedure to authenticate user
CREATE OR ALTER PROCEDURE AuthenticateUser
    @username NVARCHAR(50),
    @password NVARCHAR(100)
AS
BEGIN
    SELECT id, username, role
    FROM users
    WHERE username = @username AND password = @password;
END
GO

PRINT 'QLNV Database setup completed successfully!';
PRINT 'Database: QLNV_DB';
PRINT 'Tables created: employees, users';
PRINT 'Sample data inserted';
PRINT 'Stored procedures created';
GO
