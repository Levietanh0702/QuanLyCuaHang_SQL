import json
import re

# ------------------ Lớp Sinh Viên ------------------
class SinhVien:
    def __init__(self, ma, ten, tuoi, lop, diem):
        self.ma = ma
        self.ten = ten
        self.tuoi = tuoi
        self.lop = lop
        self.diem = diem

    def to_dict(self):
        return {
            "ma": self.ma,
            "ten": self.ten,
            "tuoi": self.tuoi,
            "lop": self.lop,
            "diem": self.diem
        }

    @staticmethod
    def from_dict(data):
        return SinhVien(data["ma"], data["ten"], data["tuoi"], data["lop"], data["diem"])

# ------------------ Lớp Quản Lý Sinh Viên ------------------
class QuanLySinhVien:
    def __init__(self):
        self.ds = []

    def khoi_tao(self):
        self.ds = []
        print("Danh sách đã được khởi tạo.")

    def danh_sach_rong(self):
        return len(self.ds) == 0

    def ma_da_ton_tai(self, ma):
        return any(sv.ma == ma for sv in self.ds)

    def them_sinh_vien(self, sv):
        if self.ma_da_ton_tai(sv.ma):
            print("Mã sinh viên đã tồn tại.")
        else:
            self.ds.append(sv)
            print("Đã thêm sinh viên.")

    def sap_xep_diem(self):
        self.ds.sort(key=lambda x: x.diem)

    def hien_thi(self):
        if not self.ds:
            print("Danh sách rỗng.")
        else:
            print("Danh sách sinh viên:")
            for sv in self.ds:
                print(f"{sv.ma} | {sv.ten} | Tuổi: {sv.tuoi} | Lớp: {sv.lop} | Điểm: {sv.diem:.2f}")

    def diem_trung_binh(self):
        if not self.ds:
            return 0
        return sum(sv.diem for sv in self.ds) / len(self.ds)

    def sv_diem_max(self):
        return max(self.ds, key=lambda x: x.diem, default=None)

    def sv_diem_min(self):
        return min(self.ds, key=lambda x: x.diem, default=None)

    def tim_ma(self, ma):
        return next((sv for sv in self.ds if sv.ma == ma), None)

    def tim_ten(self, ten):
        return [sv for sv in self.ds if ten.lower() in sv.ten.lower()]

    def xoa_ma(self, ma):
        truoc = len(self.ds)
        self.ds = [sv for sv in self.ds if sv.ma != ma]
        if len(self.ds) < truoc:
            print("Đã xóa sinh viên.")
        else:
            print("Không tìm thấy mã sinh viên.")

    def dem_sinh_vien(self):
        return len(self.ds)

    def ghi_file(self, ten_file):
        with open(ten_file, "w", encoding="utf-8") as f:
            json.dump([sv.to_dict() for sv in self.ds], f, ensure_ascii=False, indent=2)
        print("Đã ghi danh sách vào file.")

    def doc_file(self, ten_file):
        try:
            with open(ten_file, "r", encoding="utf-8") as f:
                data = json.load(f)
                self.ds = [SinhVien.from_dict(sv) for sv in data]
            print("Đã đọc danh sách từ file.")
        except FileNotFoundError:
            print("Không tìm thấy file.")

    def cap_nhat_sinh_vien(self, ma):
        sv = self.tim_ma(ma)
        if not sv:
            print("Không tìm thấy sinh viên.")
            return
        print("Nhập thông tin mới (bỏ trống để giữ nguyên):")
        ten = input("Tên mới: ")
        if ten:
            if not kiem_tra_ten(ten):
                print("Tên không hợp lệ.")
                return
            sv.ten = ten
        tuoi = input("Tuổi mới: ")
        if tuoi:
            try:
                sv.tuoi = int(tuoi)
            except:
                print("Tuổi không hợp lệ.")
                return
        lop = input("Lớp mới: ")
        if lop:
            sv.lop = lop
        diem = input("Điểm mới: ")
        if diem:
            try:
                diem = float(diem)
                if 0 <= diem <= 10:
                    sv.diem = diem
                else:
                    print("Điểm phải từ 0 đến 10.")
                    return
            except:
                print("Điểm không hợp lệ.")
                return
        print("Đã cập nhật thông tin sinh viên.")

    def xep_loai(self, diem):
        if diem >= 8:
            return "Giỏi"
        elif diem >= 6.5:
            return "Khá"
        elif diem >= 5:
            return "Trung bình"
        else:
            return "Yếu"

    def hien_thi_xep_loai(self):
        if not self.ds:
            print("Danh sách rỗng.")
        else:
            print("Danh sách sinh viên và xếp loại:")
            for sv in self.ds:
                loai = self.xep_loai(sv.diem)
                print(f"{sv.ma} | {sv.ten} | Tuổi: {sv.tuoi} | Lớp: {sv.lop} | Điểm: {sv.diem:.2f} | Xếp loại: {loai}")

# ------------------ Hỗ Trợ Nhập Sinh Viên ------------------
def kiem_tra_ten(ten):
    return re.match(r'^[a-zA-ZÀ-ỹ\s]+$', ten)

def nhap_sinh_vien():
    ma = input("Nhập mã sinh viên (chỉ số): ")
    if not ma.isdigit():
        print("Mã sinh viên không hợp lệ. Chỉ được nhập số.")
        return None

    ten = input("Nhập tên sinh viên: ")
    if not kiem_tra_ten(ten):
        print("Tên không hợp lệ. Không được chứa số hoặc ký tự đặc biệt.")
        return None

    try:
        tuoi = int(input("Nhập tuổi: "))
        lop = input("Nhập lớp: ")
        diem = float(input("Nhập điểm (0 - 10): "))
        if diem < 0 or diem > 10:
            print("Điểm không hợp lệ. Phải từ 0 đến 10.")
            return None
    except ValueError:
        print("Tuổi và điểm phải là số.")
        return None
    return SinhVien(ma, ten, tuoi, lop, diem)


# ------------------ Menu ------------------
def menu():
    ql = QuanLySinhVien()
    while True:
        print("\n===== MENU QUẢN LÝ SINH VIÊN =====")
        print("1. Khởi tạo danh sách")
        print("2. Kiểm tra danh sách rỗng")
        print("3. Thêm sinh viên")
        print("4. Hiển thị danh sách")
        print("5. Sắp xếp theo điểm")
        print("6. Tìm sinh viên theo mã")
        print("7. Tìm sinh viên theo tên")
        print("8. Xóa sinh viên theo mã")
        print("9. Sinh viên có điểm cao nhất")
        print("10. Sinh viên có điểm thấp nhất")
        print("11. Tính điểm trung bình")
        print("12. Đếm số sinh viên")
        print("13. Ghi danh sách ra file")
        print("14. Đọc danh sách từ file")
        print("15. Cập nhật thông tin sinh viên")
        print("16. Hiển thị danh sách có xếp loại")
        print("0. Thoát")
        chon = input("Nhập lựa chọn: ")

        if chon == '1':
            ql.khoi_tao()
        elif chon == '2':
            print("Danh sách rỗng." if ql.danh_sach_rong() else "Danh sách có dữ liệu.")
        elif chon == '3':
            sv = nhap_sinh_vien()
            if sv:
                ql.them_sinh_vien(sv)
        elif chon == '4':
            ql.hien_thi()
        elif chon == '5':
            ql.sap_xep_diem()
            print("Đã sắp xếp theo điểm.")
        elif chon == '6':
            ma = input("Nhập mã sinh viên: ")
            sv = ql.tim_ma(ma)
            if sv:
                print(f"{sv.ma} | {sv.ten} | Tuổi: {sv.tuoi} | Lớp: {sv.lop} | Điểm: {sv.diem:.2f}")
            else:
                print("Không tìm thấy.")
        elif chon == '7':
            ten = input("Nhập tên cần tìm: ")
            ds = ql.tim_ten(ten)
            for sv in ds:
                print(f"{sv.ma} | {sv.ten} | Tuổi: {sv.tuoi} | Lớp: {sv.lop} | Điểm: {sv.diem:.2f}")
            if not ds:
                print("Không tìm thấy sinh viên.")
        elif chon == '8':
            ma = input("Nhập mã cần xóa: ")
            ql.xoa_ma(ma)
        elif chon == '9':
            sv = ql.sv_diem_max()
            if sv:
                print(f"Sinh viên điểm cao nhất: {sv.ten} ({sv.diem})")
            else:
                print("Không có dữ liệu.")
        elif chon == '10':
            sv = ql.sv_diem_min()
            if sv:
                print(f"Sinh viên điểm thấp nhất: {sv.ten} ({sv.diem})")
            else:
                print("Không có dữ liệu.")
        elif chon == '11':
            print(f"Điểm trung bình: {ql.diem_trung_binh():.2f}")
        elif chon == '12':
            print(f"Tổng số sinh viên: {ql.dem_sinh_vien()}")
        elif chon == '13':
            ql.ghi_file("sinhvien.json")
        elif chon == '14':
            ql.doc_file("sinhvien.json")
        elif chon == '15':
            ma = input("Nhập mã sinh viên cần cập nhật: ")
            ql.cap_nhat_sinh_vien(ma)
        elif chon == '16':
            ql.hien_thi_xep_loai()
        elif chon == '0':
            print("Thoát chương trình.")
            break
        else:
            print("Lựa chọn không hợp lệ.")

# ------------------ Chạy chương trình ------------------
if __name__ == "__main__":
    menu()