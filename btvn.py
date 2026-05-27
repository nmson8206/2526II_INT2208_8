import unittest


def loan_approval_system(age, income, credit_score, employment):
    # 1. RÀNG BUỘC DỮ LIỆU ĐẦU VÀO (INPUT VALIDATION)
    if not isinstance(age, int) or not (18 <= age <= 65):
        return "Invalid Input"

    if not isinstance(income, (int, float)) or not (5.0 <= income <= 500.0):
        return "Invalid Input"

    if not isinstance(credit_score, int) or not (300 <= credit_score <= 850):
        return "Invalid Input"

    if employment not in ["C", "F"]:
        return "Invalid Input"

    # Làm tròn thu nhập đến 1 chữ số thập phân theo nghiệp vụ đề bài
    income = round(float(income), 1)

    # 2. PHÂN LOẠI RỦI RO TÍN DỤNG
    if 300 <= credit_score <= 500:
        risk = "High"
    elif 501 <= credit_score <= 700:
        risk = "Medium"
    else:
        risk = "Low"

    # 3. THỰC THI LOGIC NGHIỆP VỤ (BUSINESS RULES)
    # Quy tắc R1: Khách hàng có High Risk luôn bị REJECT
    if risk == "High":
        return "REJECT"

    # Nhóm khách hàng có thu nhập dưới 15.0 triệu
    if income < 15.0:
        # Quy tắc R2 & R3: Thu nhập thấp + (Làm tự do HOẶC Rủi ro trung bình) -> REJECT
        if employment == "F" or risk == "Medium":
            return "REJECT"
        # Quy tắc R4: Thu nhập thấp + Có hợp đồng + Rủi ro thấp -> MANUAL REVIEW
        if employment == "C" and risk == "Low":
            return "MANUAL REVIEW"

    # Nhóm khách hàng có thu nhập từ 15.0 triệu trở lên
    else:
        # Quy tắc R5: Thu nhập cao + Rủi ro vừa/thấp + Có hợp đồng -> APPROVE
        if (risk == "Low" or risk == "Medium") and employment == "C":
            return "APPROVE"
        # Quy tắc R6: Thu nhập cao + Rủi ro vừa/thấp + Làm tự do -> MANUAL REVIEW
        if (risk == "Low" or risk == "Medium") and employment == "F":
            return "MANUAL REVIEW"

    return "REJECT"


class TestLoanApprovalSystem(unittest.TestCase):
    def test_all_cases(self):
        test_suite = [
            # [ID, age, income, credit_score, employment, expected_result]
            ("TC01", 17, 50.0, 700, "C", "Invalid Input"),
            ("TC02", 66, 50.0, 700, "C", "Invalid Input"),
            ("TC03", 30, 4.9, 700, "C", "Invalid Input"),
            ("TC04", 30, 500.1, 700, "C", "Invalid Input"),
            ("TC05", 30, 50.0, 299, "C", "Invalid Input"),
            ("TC06", 30, 50.0, 851, "C", "Invalid Input"),
            ("TC07", 30, 50.0, 700, "X", "Invalid Input"),
            ("TC08", 18, 100.0, 300, "C", "REJECT"),
            ("TC09", 65, 200.0, 500, "F", "REJECT"),
            ("TC10", 30, 5.0, 501, "C", "REJECT"),
            ("TC11", 30, 14.9, 700, "F", "REJECT"),
            ("TC12", 30, 10.0, 701, "F", "REJECT"),
            ("TC13", 30, 12.0, 850, "C", "MANUAL REVIEW"),
            ("TC14", 30, 15.0, 750, "C", "APPROVE"),
            ("TC15", 30, 500.0, 600, "C", "APPROVE"),
            ("TC16", 30, 15.1, 800, "F", "MANUAL REVIEW"),
            ("TC17", 30, 50.0, 550, "F", "MANUAL REVIEW"),
        ]

        print("bat dau chay test")
        passed_count = 0
        for tc_id, age, inc, cs, emp, expected in test_suite:
            actual = loan_approval_system(age, inc, cs, emp)
            with self.subTest(tc_id=tc_id):
                self.assertEqual(actual, expected, f"Thất bại tại {tc_id}!")
                passed_count += 1
                print(f" -> {tc_id}: PASSED (Đầu vào: age={age}, inc={inc}, cs={cs}, emp='{emp}' -> Nhận về: {actual})")

        print(f"Tổng số test cases thực thi: {len(test_suite)}")
        print(f"Số lượng thành công (PASSED): {passed_count}/{len(test_suite)}")


if __name__ == "__main__":
    unittest.main()