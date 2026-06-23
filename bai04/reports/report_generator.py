from datetime import datetime
from pathlib import Path

from colorama import Fore, Style, init

from utils.score_utils import calculate_average, classify_student

init(autoreset=True)


def display_student_scores(records):
    if not records:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return

    print("--- DANH SÁCH ĐIỂM SINH VIÊN ---")
    for i, student in enumerate(records, 1):
        avg = calculate_average(student["scores"])
        classification = classify_student(avg)
        print(f"{i}. [{student['student_id']}] {student['name']} | " f"Điểm: {student['scores']} | ĐTB: {avg:.2f} - {classification}")
    print("---------------------------------")


def export_learning_report(records):
    if not records:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return

    total = len(records)
    passed = 0

    for s in records:
        avg = calculate_average(s["scores"])
        if avg >= 5:
            passed += 1

    failed = total - passed
    report_path = Path(__file__).resolve().parent / "learning_report.txt"

    with report_path.open("w", encoding="utf-8") as f:
        f.write("=== BÁO CÁO HỌC TẬP ===\n")
        f.write(f"Thời gian: {datetime.now()}\n")
        f.write(f"Tổng SV: {total}\n")
        f.write(f"Đạt: {passed}\n")
        f.write(f"Cần cải thiện: {failed}\n")

    print("--- XUẤT BÁO CÁO HỌC TẬP ---")
    print(f"Tổng số sinh viên: {total}")
    print(f"Số sinh viên đạt yêu cầu: {passed}")
    print(f"Số sinh viên cần cải thiện: {failed}")

    print(Fore.GREEN + ">> Đã xuất báo cáo ra file learning_report.txt" + Style.RESET_ALL)