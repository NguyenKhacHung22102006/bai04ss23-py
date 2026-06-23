from data.students import student_records
from reports import report_generator
from utils import string_utils, random_utils


def main():
    while True:
        print("\n===== HỆ THỐNG TIỆN ÍCH HỌC TẬP =====")
        print("1. Xem điểm")
        print("2. Chuẩn hóa tên")
        print("3. Sinh mã bài tập")
        print("4. Xuất báo cáo")
        print("5. Thoát")
        print("=====================================")

        choice = input("Chọn chức năng (1-5): ")

        try:
            choice = int(choice)
        except:
            print("Chức năng không hợp lệ.")
            continue

        if choice == 1:
            report_generator.display_student_scores(student_records)

        elif choice == 2:
            string_utils.normalize_student_names(student_records)

        elif choice == 3:
            code = random_utils.generate_assignment_code()
            print(f"Mã bài tập của bạn là: {code}")

        elif choice == 4:
            report_generator.export_learning_report(student_records)

        elif choice == 5:
            print("Cảm ơn bạn đã sử dụng hệ thống!")
            break

        else:
            print("Chức năng không hợp lệ. Vui lòng chọn từ 1 đến 5.")


if __name__ == "__main__":
    main()