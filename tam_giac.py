import unittest


def classify_triangle(a, b, c):
    """
    Hàm phân loại tam giác dựa trên độ dài 3 cạnh.
    Ràng buộc: a, b, c nguyên dương thuộc [1, 100]
    """
    # 1. Kiểm tra kiểu dữ liệu và khoảng giá trị biên
    if not (isinstance(a, int) and isinstance(b, int) and isinstance(c, int)):
        return "Invalid Input"
    if not (1 <= a <= 100 and 1 <= b <= 100 and 1 <= c <= 100):
        return "Invalid Input"

    # 2. Kiểm tra bất đẳng thức tam giác
    if not (a + b > c and a + c > b and b + c > a):
        return "Not a Triangle"

    # 3. Phân loại logic nghiệp vụ
    if a == b and b == c:
        return "Equilateral"
    elif a == b or b == c or a == c:
        return "Isosceles"
    else:
        return "Scalene"


class TestTriangleClassifier(unittest.TestCase):
    """Bộ Test Suite tự động chạy 11 Test Cases đã thiết kế"""

    def test_tc01_boundary_valid_low(self):
        self.assertEqual(classify_triangle(1, 50, 50), "Isosceles")

    def test_tc02_boundary_invalid_low(self):
        self.assertEqual(classify_triangle(0, 50, 50), "Invalid Input")

    def test_tc03_boundary_valid_high(self):
        self.assertEqual(classify_triangle(60, 100, 60), "Isosceles")

    def test_tc04_boundary_invalid_high(self):
        self.assertEqual(classify_triangle(50, 50, 101), "Invalid Input")

    def test_tc05_not_a_triangle_v1(self):
        self.assertEqual(classify_triangle(10, 20, 40), "Not a Triangle")

    def test_tc06_not_a_triangle_v2(self):
        self.assertEqual(classify_triangle(10, 10, 20), "Not a Triangle")

    def test_tc07_equilateral(self):
        self.assertEqual(classify_triangle(50, 50, 50), "Equilateral")

    def test_tc08_isosceles_ab(self):
        self.assertEqual(classify_triangle(50, 50, 70), "Isosceles")

    def test_tc09_isosceles_bc(self):
        self.assertEqual(classify_triangle(70, 50, 50), "Isosceles")

    def test_tc10_isosceles_ac(self):
        self.assertEqual(classify_triangle(50, 70, 50), "Isosceles")

    def test_tc11_scalene(self):
        self.assertEqual(classify_triangle(3, 4, 5), "Scalene")


if __name__ == "__main__":
    print("--- ĐANG CHẠY TEST SUITE ---")
    suite = unittest.TestLoader().loadTestsFromTestCase(TestTriangleClassifier)
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)

    # Xuất báo cáo ngắn gọn
    print("\n--- KẾT QUẢ KIỂM THỬ (REPORT) ---")
    print(f"Tổng số test case chạy: {result.testsRun}")
    print(f"Số lượng PASSED       : {result.testsRun - len(result.failures) - len(result.errors)}")
    print(f"Số lượng FAILED       : {len(result.failures)}")