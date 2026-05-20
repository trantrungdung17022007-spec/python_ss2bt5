
patient_name = input("Nhập họ tên bệnh nhân (VD: Nguyễn Văn A): ").strip()

try:
    patient_age = int(input("Nhập tuổi (VD: 25): "))
    spo2_level = int(input("Nhập SpO2 (0-100, VD: 98): "))
    heart_rate = int(input("Nhập nhịp tim (bpm, VD: 75): "))
except ValueError:
    print("❌ LỖI: Dữ liệu phải là số hợp lệ!")
    exit()

has_insurance = input("Bạn có BHYT không? (chỉ nhập 'yes' hoặc 'no'): ").strip().lower()
if (
    patient_name == "" or
    patient_age < 0 or
    spo2_level < 0 or spo2_level > 100 or
    heart_rate < 0 or
    has_insurance not in ["yes", "no"]
):
    print("❌ LỖI: Dữ liệu nhập không hợp lệ!")
    exit()
if spo2_level < 90 or heart_rate > 120:
    triage = "🔴 RED - CẤP CỨU KHẨN"
elif (90 <= spo2_level <= 95) or (100 <= heart_rate <= 120):
    triage = "🟡 YELLOW - THEO DÕI SÁT"
else:
    triage = "🟢 GREEN - KHÁM THƯỜNG"

base_fee = 500000

if patient_age < 6 or patient_age >= 80:
    fee = 0
elif has_insurance == "yes":
    fee = base_fee * 0.5
else:
    fee = base_fee

print("\n===== PHIẾU KHÁM BỆNH ĐIỆN TỬ =====")
print(f"Tên bệnh nhân : {patient_name}")
print(f"Tuổi          : {patient_age}")
print(f"SpO2          : {spo2_level}%")
print(f"Nhịp tim      : {heart_rate} bpm")
print(f"Phân luồng    : {triage}")
print(f"Viện phí      : {int(fee):,} VNĐ")
print("===================================")

print("\n----- SYSTEM LOG -----")
print(f"patient_name  ({type(patient_name)}) = {patient_name}")
print(f"patient_age   ({type(patient_age)}) = {patient_age}")
print(f"spo2_level    ({type(spo2_level)}) = {spo2_level}")
print(f"heart_rate    ({type(heart_rate)}) = {heart_rate}")
print(f"has_insurance ({type(has_insurance)}) = {has_insurance}")
print(f"fee           ({type(fee)}) = {fee}")
print("----------------------")