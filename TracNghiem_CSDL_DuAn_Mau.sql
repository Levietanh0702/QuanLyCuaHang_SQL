--Cơ sở dữ liệu Dự án mẫu để học câu lệnh SQL cơ bản
use master;
go
if exists(select * from sysdatabases where name='DuAn_Mau')
	drop database DuAn_Mau;
go
Create database DuAn_Mau;
go
Use DuAn_Mau;
go
CREATE TABLE NhanVien (
    MaNV CHAR(4) PRIMARY KEY,
    HoTen NVARCHAR(50),
    PhongBan NVARCHAR(50),
    ChucVu NVARCHAR(50),
    Luong INT
);
go
INSERT INTO NhanVien (MaNV, HoTen, PhongBan, ChucVu, Luong)
VALUES
('NV01', N'Nguyễn Văn An', N'KinhDoanh', N'Trưởng phòng', 20000),
('NV02', N'Trần Thị Bích', N'KếToán', 'Nhân viên', 15000),
('NV03', N'Lê Hồng Cường', N'KinhDoanh', N'Nhân viên', 12000),
('NV04', N'Phạm Văn Dũng', N'NhânSự', N'Nhân viên', 13000),
('NV05', N'Hoàng Minh Anh', N'KếToán', N'Trưởng phòng', 18000);

go
CREATE TABLE DuAn (
    MaDA CHAR(4) PRIMARY KEY,
    TenDuAn NVARCHAR(50),
    MaNVQuanLy CHAR(4),
    FOREIGN KEY (MaNVQuanLy) REFERENCES NhanVien(MaNV)
);
go
INSERT INTO DuAn (MaDA, TenDuAn, MaNVQuanLy)
VALUES
('DA01', N'Dự án A', 'NV01'),
('DA02', N'Dự án B', 'NV02'),
('DA03', N'Dự án C', 'NV03'),
('DA04', N'Dự án D', 'NV05'),
('DA05', N'Dự án E', 'NV04');

go
CREATE TABLE ThamGia (
    MaNV CHAR(4),
    MaDA CHAR(4),
    SoGioLam INT,
    PRIMARY KEY (MaNV, MaDA),
    FOREIGN KEY (MaNV) REFERENCES NhanVien(MaNV),
    FOREIGN KEY (MaDA) REFERENCES DuAn(MaDA)
);
go
INSERT INTO ThamGia (MaNV, MaDA, SoGioLam)
VALUES
('NV01', 'DA01', 120),
('NV01', 'DA03', 50),
('NV02', 'DA02', 200),
('NV03', 'DA01', 100),
('NV03', 'DA03', 75),
('NV04', 'DA05', 180),
('NV05', 'DA04', 160);
