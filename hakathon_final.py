from tabulate import tabulate
class Patient:
    def __init__(self,id,name,age,disease_name,examination_fee,medicine_fee,test_fee,insurance_discount):
        self.id=id
        self.name=name
        self.age=age
        self.disease_name=disease_name
        self.examination_fee =examination_fee 
        self.medicine_fee =medicine_fee 
        self.test_fee =test_fee 
        self.insurance_discount =insurance_discount 
        self.calculate_hospital_fee()
        self.classify_fee()

    def calculate_hospital_fee(self):
        total_hospital_fee =self.examination_fee+self.medicine_fee+self.test_fee-self.insurance_discount
        self.total_hospital_fee =total_hospital_fee

    def classify_fee(self):
        total_hospital_fee =self.examination_fee+self.medicine_fee+self.test_fee-self.insurance_discount
        if total_hospital_fee < 500000:
            self.fee_type ="Thấp"
        elif total_hospital_fee > 500000 and total_hospital_fee < 2000000:
            self.fee_type ="Trung bình"
        elif total_hospital_fee > 2000000 and total_hospital_fee < 5000000:
            self.fee_type="Cao"
        else:
            self.fee_type=" Rất cao"

class PatientManager():
    def __init__(self):
        self.patients=[
            Patient("BN1","Lâm",28,"Suy dinh dưỡng",500000,200000,400000,400000),
            Patient("BN2","Huy",29,"Suy dinh dưỡng",900000,700000,400000,300000)
            ]
        

    def add_patient(self):
        while True:
            new_id=input("Nhập id bệnh nhân mới:").strip().upper()
            is_found=False
            if not new_id:
                print("Mã bệnh nhân không đc để trống!")
                continue
            for patient in self.patients:
                if patient.id== new_id:
                    is_found=True
                    break
            
            if is_found:
                print("Mã bệnh nhân không đc trùng")
                continue
            else:
                break
        while True:
            name=input("Nhập tên bệnh nhân mới:").strip()
            
            if not name:
                print("Tên bệnh nhân không đc để trống!")
                continue
            else:
                break
        while True:
            try:
                age=int(input("Nhập tuổi bệnh nhân mới:"))
                if age <0 or age >120:
                    print("Tuổi phải từ 0 tới 120")
                    continue
                else:
                    break
            except ValueError:
                print("Vui lòng nhập số")
        while True:
            disease_name=input("Nhập tên bệnh của bệnh nhân :").strip()
            
            if not disease_name:
                print("Tên bệnh của bệnh nhân không đc để trống!")
                continue
            else:
                break
        
        while True:
            try:
                examination_fee=int(input("Nhập phí khám của bệnh nhân: "))
                if examination_fee <0 :
                    print("phí khám của bệnh nhân phải lớn hơn hoặc bằng 0")
                    continue
                else:
                    break
            except ValueError:
                print("Vui lòng nhập số")
        while True:
            try:
                medicine_fee=int(input("Nhập phí thuốc của bệnh nhân: "))
                if medicine_fee <0 :
                    print("phí thuốc của bệnh nhân phải lớn hơn hoặc bằng 0")
                    continue
                else:
                    break
            except ValueError:
                print("Vui lòng nhập số")
        while True:
            try:
                test_fee=int(input("Nhập phí xét nghiệm của bệnh nhân: "))
                if test_fee <0 :
                    print("phí xét nghiệm của bệnh nhân phải lớn hơn hoặc bằng 0")
                    continue
                else:
                    break
            except ValueError:
                print("Vui lòng nhập số")
        while True:
            try:
                insurance_discount=int(input("Nhập bảo hiểm hỗ trợ của bệnh nhân: "))
                if insurance_discount <0 :
                    print("bảo hiểm hỗ trợ của bệnh nhân phải lớn hơn hoặc bằng 0")
                    continue
                else:
                    break
            except ValueError:
                print("Vui lòng nhập số")

        new_patient=Patient(new_id,name,age,disease_name,examination_fee,medicine_fee,test_fee,insurance_discount)
        self.patients.append(new_patient)  
        print("Thêm bệnh nhân thành công!")

    def show_all(self):
        info=[]
        for patient in self.patients:
            info.append([
                patient.id,
                patient.name,
                patient.age,
                patient.disease_name,
                patient.examination_fee,
                patient.medicine_fee,
                patient.test_fee,
                patient.insurance_discount,
                patient.total_hospital_fee,
                patient.fee_type
            ])
        print(tabulate(info,headers=["Mã BN","Tên BN","Tuổi","Tên bệnh","Phí khám","Phí thuốc","Phí xét nghiệm","Bảo hiểm hỗ trợ","Tổng viện phí ","Phân loại "],tablefmt="github"))


    def update_patient(self):
        while True:
            id=input("Nhập id bệnh nhân cần cập nhật:").strip().upper()
            is_found=False
            if not id:
                print("Mã bệnh nhân không đc để trống!")
                continue
            for patient in self.patients:
                if patient.id== id:
                    while True:
                        try:
                            new_examination_fee=int(input("Nhập phí khám của bệnh nhân: "))
                            if new_examination_fee <0 :
                                print("phí khám của bệnh nhân phải lớn hơn hoặc bằng 0")
                                continue
                            else:
                                patient.examination_fee=new_examination_fee
                                break
                        except ValueError:
                            print("Vui lòng nhập số")
                    while True:
                        try:
                            new_medicine_fee=int(input("Nhập phí thuốc của bệnh nhân: "))
                            if new_medicine_fee <0 :
                                print("phí thuốc của bệnh nhân phải lớn hơn hoặc bằng 0")
                                continue
                            else:
                                patient.medicine_fee=new_medicine_fee
                                break
                        except ValueError:
                            print("Vui lòng nhập số")
                    while True:
                        try:
                            new_test_fee=int(input("Nhập phí xét nghiệm của bệnh nhân: "))
                            if new_test_fee <0 :
                                print("phí xét nghiệm của bệnh nhân phải lớn hơn hoặc bằng 0")
                                continue
                            else:
                                patient.test_fee=new_test_fee
                                break
                        except ValueError:
                            print("Vui lòng nhập số")
                    while True:
                        try:
                            new_insurance_discount=int(input("Nhập bảo hiểm hỗ trợ của bệnh nhân: "))
                            if new_insurance_discount <0 :
                                print("bảo hiểm hỗ trợ của bệnh nhân phải lớn hơn hoặc bằng 0")
                                continue
                            else:
                                patient.insurance_discount=new_insurance_discount
                                break
                        except ValueError:
                            print("Vui lòng nhập số")
                    
                    patient.calculate_hospital_fee()
                    patient.classify_fee()
                    is_found=True
                    break
            
            if not is_found:
                print(" không tìm thấy Mã bệnh nhân ")
                break
            else:
                break
    def delete_patient(self):
        while True:
            id=input("Nhập id bệnh nhân cần xóa:").strip().upper()
            is_found=False
            if not id:
                print("Mã bệnh nhân không đc để trống!")
                continue
            for patient in self.patients:
                if patient.id== id:
                    choice=input("Bạn có chắc muốn xóa bệnh nhân này ko? Y/N:").strip().upper()
                    is_found=True
                    if choice=="Y":
                        self.patients.remove(patient)
                        print(f"xóa thành công bệnh nhân {patient.name}")
                        break
                    elif choice=="N":
                        print("Hủy xóa")
                        break
                    
            
            if not  is_found:
                print(" không tìm thấy Mã bệnh nhân ")
                continue
            else:
                break

    def search_patient(self):
        while True:
            found_id=input("Nhập id bệnh nhân cần tìm :").strip().upper()
            is_found=False
            if not found_id:
                print("Mã bệnh nhân không đc để trống!")
                continue
            info=[]
            for patient in self.patients:
                if patient.id== found_id:
                    info.append([
                        patient.id,
                        patient.name,
                        patient.age,
                        patient.disease_name,
                        patient.examination_fee,
                        patient.medicine_fee,
                        patient.test_fee,
                        patient.insurance_discount,
                        patient.total_hospital_fee,
                        patient.fee_type
                    ])
                    print(tabulate(info,headers=["Mã BN","Tên BN","Tuổi","Tên bệnh","Phí khám","Phí thuốc","Phí xét nghiệm","Bảo hiểm hỗ trợ","Tổng viện phí ","Phân loại "],tablefmt="github"))
                    is_found=True
                    break
            
            if not  is_found:
                print(" không tìm thấy Mã bệnh nhân")
                continue
            else:
                break


def main():
    patient=PatientManager()
    while True:
        try:
            choice=int(input("""
================ MENU ================
1. Hiển thị danh sách bệnh nhân
2. Thêm bệnh nhân mới
3. Cập nhật viện phí bệnh nhân
4. Xóa bệnh nhân
5. Tìm kiếm bệnh nhân
6. Thoát
=====================================
Nhập lựa chọn của bạn:
"""))
            match choice:
                case 1:
                    patient.show_all()
                case 2:
                    patient.add_patient()
                case 3:
                    patient.update_patient()
                case 4:
                    patient.delete_patient()
                case 5:
                    patient.search_patient()
                case 6:
                    print("Thoát chương trình")
                    break
        

        except ValueError:
            print("Vui lòng nhập số!")

if __name__=="__main__":
    main()