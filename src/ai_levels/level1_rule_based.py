"""
🤖 CẤP ĐỘ 1: RULE-BASED BOT
(Chatbot dựa trên luật if/else cố định)
"""

def rule_based_bot(user_input: str) -> str:
    text = user_input.lower()

    # Chào hỏi
    if any(word in text for word in ["chào", "hello"]):
        return "Xin chào! Tôi là Rule-Based Bot (Cấp độ 1). Tôi có thể giúp gì cho bạn?"

    # Test case 1
    elif "sinh viên năm nhất" in text or (
        "công nghệ thông tin" in text and "môn cơ sở" in text
    ):
        return (
            "Sinh viên năm nhất ngành Công nghệ Thông tin thường học các môn cơ sở như: "
            "Lập trình nhập môn, Toán cao cấp, Đại số tuyến tính, Cấu trúc dữ liệu, "
            "Kiến trúc máy tính, Cơ sở dữ liệu, Tiếng Anh và các môn đại cương."
        )

    # Test case 2
    elif "học cải thiện" in text or "học lại" in text:
        return (
            "Sinh viên có thể đăng ký học cải thiện để nâng điểm hoặc học lại nếu không đạt. "
            "Việc đăng ký phụ thuộc vào quy định học vụ và kế hoạch từng học kỳ."
        )

    # Test case 3
    elif "ai101" in text or "trí tuệ nhân tạo" in text:
        return (
            "Xin lỗi, chatbot Rule-Based không thể tra cứu thông tin môn AI101 hoặc môn tiên quyết. "
            "Chức năng này cần sử dụng cơ sở dữ liệu hoặc tool tra cứu."
        )

    # Test case 4
    elif "lập trình web" in text or "nguyễn văn a" in text:
        return (
            "Xin lỗi, chatbot Rule-Based không thể tìm kiếm khóa học hoặc lịch giảng dạy."
        )

    # Test case 5
    elif "khongtontai999" in text:
        return (
            "Không tìm thấy mã môn KHONGTONTAI999. "
            "Vui lòng kiểm tra lại mã môn hoặc học kỳ."
        )

    else:
        return "Xin lỗi, tôi chưa được lập trình để trả lời câu hỏi này."


if __name__ == "__main__":
    print("=== DEMO RULE-BASED BOT ===")

    test_queries = [
        "Chào bạn",
        "Sinh viên năm nhất ngành Công nghệ Thông tin thường sẽ học những môn cơ sở nào?",
        "Quy định về việc đăng ký học cải thiện điểm hoặc học lại như thế nào?",
        "Cho tôi biết thông tin chi tiết về môn học Trí Tuệ Nhân Tạo (mã AI101)",
        "Tìm các khóa học liên quan đến Lập trình Web",
        "Tra cứu lịch học của mã môn KHONGTONTAI999"
    ]

    for q in test_queries:
        print(f"User: {q}")
        print(f"Bot : {rule_based_bot(q)}\n")