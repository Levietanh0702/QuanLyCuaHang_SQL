USE [master]
GO
if exists(select * from sysdatabases where name ='SinhVien_Mau')
	drop database SinhVien_Mau;
go
CREATE DATABASE [SinhVien_Mau]
GO
USE [SinhVien_Mau]
GO
CREATE TABLE [dbo].[DiemThi](
	[MaSV] [char](4) NOT NULL,
	[MaMon] [char](4) NOT NULL,
	[Diem] [int] NULL,
PRIMARY KEY CLUSTERED 
(
	[MaSV] ASC,
	[MaMon] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY]
) ON [PRIMARY]
GO
CREATE TABLE [dbo].[MonHoc](
	[MaMon] [char](4) NOT NULL,
	[TenMon] [nvarchar](50) NULL,
PRIMARY KEY CLUSTERED 
(
	[MaMon] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY]
) ON [PRIMARY]
go
CREATE TABLE [dbo].[SinhVien](
	[MaSV] [char](4) NOT NULL,
	[HoTen] [nvarchar](50) NULL,
	[NamSinh] [int] NULL,
	[GioiTinh] [nvarchar](10) NULL,
	[Khoa] [nvarchar](50) NULL,
PRIMARY KEY CLUSTERED 
(
	[MaSV] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY]
) ON [PRIMARY]
GO
INSERT [dbo].[DiemThi] ([MaSV], [MaMon], [Diem]) VALUES (N'SV01', N'MH01', 8)
GO
INSERT [dbo].[DiemThi] ([MaSV], [MaMon], [Diem]) VALUES (N'SV01', N'MH02', 7)
GO
INSERT [dbo].[DiemThi] ([MaSV], [MaMon], [Diem]) VALUES (N'SV02', N'MH01', 9)
GO
INSERT [dbo].[DiemThi] ([MaSV], [MaMon], [Diem]) VALUES (N'SV03', N'MH01', 6)
GO
INSERT [dbo].[DiemThi] ([MaSV], [MaMon], [Diem]) VALUES (N'SV03', N'MH02', 8)
GO
INSERT [dbo].[DiemThi] ([MaSV], [MaMon], [Diem]) VALUES (N'SV04', N'MH03', 5)
GO
INSERT [dbo].[DiemThi] ([MaSV], [MaMon], [Diem]) VALUES (N'SV05', N'MH01', 7)
GO
INSERT [dbo].[DiemThi] ([MaSV], [MaMon], [Diem]) VALUES (N'SV05', N'MH02', 6)
GO
INSERT [dbo].[MonHoc] ([MaMon], [TenMon]) VALUES (N'MH01', N'Toán')
GO
INSERT [dbo].[MonHoc] ([MaMon], [TenMon]) VALUES (N'MH02', N'Lý')
GO
INSERT [dbo].[MonHoc] ([MaMon], [TenMon]) VALUES (N'MH03', N'Hóa')
GO
INSERT [dbo].[SinhVien] ([MaSV], [HoTen], [NamSinh], [GioiTinh], [Khoa]) VALUES (N'SV01', N'Nguyễn Văn A', 1999, N'Nam', N'CNTT')
GO
INSERT [dbo].[SinhVien] ([MaSV], [HoTen], [NamSinh], [GioiTinh], [Khoa]) VALUES (N'SV02', N'Trần Thị B', 2000, N'Nữ', N'KinhTế')
GO
INSERT [dbo].[SinhVien] ([MaSV], [HoTen], [NamSinh], [GioiTinh], [Khoa]) VALUES (N'SV03', N'Lê Hồng C', 1998, N'Nam', N'CNTT')
GO
INSERT [dbo].[SinhVien] ([MaSV], [HoTen], [NamSinh], [GioiTinh], [Khoa]) VALUES (N'SV04', N'Nguyễn Thị D', 1999, N'Nữ', N'Y')
GO
INSERT [dbo].[SinhVien] ([MaSV], [HoTen], [NamSinh], [GioiTinh], [Khoa]) VALUES (N'SV05', N'Hoàng Văn E', 2000, N'Nam', N'CNTT')
GO
INSERT [dbo].[SinhVien] ([MaSV], [HoTen], [NamSinh], [GioiTinh], [Khoa]) VALUES (N'SV06', N'Trần Đăng Công', 1999, N'Nam', N'CNTT')
GO
ALTER TABLE [dbo].[DiemThi]  WITH CHECK ADD FOREIGN KEY([MaMon])
REFERENCES [dbo].[MonHoc] ([MaMon])
GO
ALTER TABLE [dbo].[DiemThi]  WITH CHECK ADD FOREIGN KEY([MaSV])
REFERENCES [dbo].[SinhVien] ([MaSV])
GO
USE [master]
GO
ALTER DATABASE [SinhVien_Mau] SET  READ_WRITE 
GO
