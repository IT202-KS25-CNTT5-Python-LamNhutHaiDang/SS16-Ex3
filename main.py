patients = [
    ["BN001", "Nguyen Van A", "Nam", "Viem Phoi"],
    ["BN002", "Tran Thi B", "Nu", "Sot Xuat Huyet"]
]


def validate_gender(g):
    g = g.strip().lower()
    return g in ["nam", "nu"]


def find_patient_index(plist, pid):
    pid = pid.strip().upper()
    for i, p in enumerate(plist):
        if p[0].strip().upper() == pid:
            return i
    return -1


def is_empty(s):
    return len(s.strip()) == 0


def display_patients(plist):
    print("\n----- DANH SACH BENH NHAN -----")
    if not plist:
        print("Hien khong co benh nhan nao.")
        return

    for i, p in enumerate(plist, 1):
        print(f"{i}. Ma: {p[0]} | Ten: {p[1]} | Gioi tinh: {p[2]} | Benh: {p[3]}")


def add_patient(plist):
    print("\n----- TIEN NHAN BENH NHAN MOI -----")

    pid = input("Nhap ma benh nhan: ")
    if is_empty(pid):
        print("Ma benh nhan khong duoc de trong!")
        return

    pid = pid.strip().upper()

    if find_patient_index(plist, pid) != -1:
        print("Ma benh nhan da ton tai trong he thong!")
        return

    name = input("Nhap ten benh nhan: ")
    if is_empty(name):
        print("Ten benh nhan khong duoc de trong!")
        return
    name = name.strip().title()

    gender = input("Nhap gioi tinh Nam/Nu: ")
    while not validate_gender(gender):
        print("Gioi tinh khong hop le, vui long nhap lai!")
        gender = input("Nhap gioi tinh Nam/Nu: ")
    gender = gender.strip().capitalize()

    diag = input("Nhap chan doan benh: ")
    if is_empty(diag):
        print("Chan doan khong duoc de trong!")
        return
    diag = diag.strip().capitalize()

    plist.append([pid, name, gender, diag])
    print("Tiep nhan benh nhan thanh cong!")


def update_diagnosis(plist):
    print("\n----- CAP NHAT CHAN DOAN -----")

    pid = input("Nhap ma benh nhan: ")
    if is_empty(pid):
        print("Ma benh nhan khong duoc de trong!")
        return

    idx = find_patient_index(plist, pid)

    if idx == -1:
        print(f"Khong tim thay ho so {pid.strip().upper()}!")
        return

    print(f"Tim thay: {plist[idx][1]}")
    print(f"Chan doan hien tai: {plist[idx][3]}")

    new_diag = input("Nhap chan doan moi: ")
    if is_empty(new_diag):
        print("Chan doan khong duoc de trong!")
        return

    plist[idx][3] = new_diag.strip().capitalize()
    print("Cap nhat thanh cong!")


def search_by_disease(plist):
    print("\n----- TIM KIEM BENH -----")

    key = input("Nhap tu khoa: ")
    if is_empty(key):
        print("Tu khoa khong duoc de trong!")
        return

    key = key.lower()
    res = []

    for p in plist:
        if key in p[3].lower():
            res.append(p)

    if not res:
        print("Khong tim thay benh nhan nao.")
    else:
        for i, p in enumerate(res, 1):
            print(f"{i}. Ma: {p[0]} | Ten: {p[1]} | Gioi tinh: {p[2]} | Benh: {p[3]}")

    print(f"Tong cong: {len(res)}")


def main():
    while True:
        print("\n===== MENU =====")
        print("1. Hien thi")
        print("2. Them benh nhan")
        print("3. Cap nhat chan doan")
        print("4. Tim kiem benh")
        print("5. Thoat")

        c = input("Chon: ").strip()

        match c:
            case "1":
                display_patients(patients)
            case "2":
                add_patient(patients)
            case "3":
                update_diagnosis(patients)
            case "4":
                search_by_disease(patients)
            case "5":
                print("Tam biet!")
                break
            case _:
                print("Lua chon khong hop le!")


main()