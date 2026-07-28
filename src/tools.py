"""
🛠️ TOOL REGISTRY & SCHEMAS
Role 2: Tool & Spec Engineer

Nơi khai báo tất cả các công cụ (Tools)
mà ReAct Agent có thể sử dụng.
"""

# ==========================
# TOOL 1: Tìm khóa học
# ==========================

def search_courses(keyword: str) -> str:
    """
    Tìm khóa học theo từ khóa.
    """
    try:
        if not keyword:
            return "❌ Lỗi: Vui lòng nhập từ khóa."

        courses = {
            "python": [
                "Python Cơ bản - 10 tuần - 3.000.000 VNĐ",
                "Python Nâng cao - 8 tuần - 3.500.000 VNĐ"
            ],
            "ai": [
                "AI Cơ bản - 12 tuần - 4.500.000 VNĐ",
                "Machine Learning - 14 tuần - 5.000.000 VNĐ"
            ],
            "web": [
                "HTML/CSS Cơ bản - 6 tuần - 2.000.000 VNĐ",
                "ReactJS - 10 tuần - 4.000.000 VNĐ"
            ]
        }

        keyword = keyword.lower()

        if keyword in courses:
            return "\n".join(courses[keyword])

        return f"Không tìm thấy khóa học liên quan đến '{keyword}'."

    except Exception as e:
        return f"❌ Lỗi khi tìm khóa học: {e}"


# ==========================
# TOOL 2: Xem chi tiết khóa học
# ==========================

def get_course_detail(course_name: str) -> str:
    """
    Xem thông tin chi tiết của một khóa học.
    """
    try:
        if not course_name:
            return "❌ Lỗi: Chưa nhập tên khóa học."

        course_name = course_name.lower()

        if "python" in course_name:
            return (
                "📘 Python Cơ bản\n"
                "- Thời lượng: 10 tuần\n"
                "- Học phí: 3.000.000 VNĐ\n"
                "- Lịch học: T2 - T4 - T6\n"
                "- Giảng viên: Nguyễn Văn A"
            )

        if "ai" in course_name:
            return (
                "🤖 AI Cơ bản\n"
                "- Thời lượng: 12 tuần\n"
                "- Học phí: 4.500.000 VNĐ\n"
                "- Yêu cầu: Biết Python cơ bản"
            )

        if "react" in course_name:
            return (
                "⚛️ ReactJS\n"
                "- Thời lượng: 10 tuần\n"
                "- Học phí: 4.000.000 VNĐ"
            )

        return "Không có thông tin khóa học."

    except Exception as e:
        return f"❌ Lỗi khi lấy thông tin khóa học: {e}"


# ==========================
# TOOL 3: Gợi ý khóa học
# ==========================

def recommend_course(interest: str) -> str:
    """
    Gợi ý lộ trình học theo sở thích.
    """
    try:
        if not interest:
            return "❌ Lỗi: Chưa nhập lĩnh vực quan tâm."

        interest = interest.lower()

        if "ai" in interest:
            return (
                "Lộ trình AI đề xuất:\n"
                "1. Python Cơ bản\n"
                "2. AI Cơ bản\n"
                "3. Machine Learning"
            )

        if "web" in interest:
            return (
                "Lộ trình Web đề xuất:\n"
                "1. HTML/CSS\n"
                "2. JavaScript\n"
                "3. ReactJS"
            )

        return "Chưa có lộ trình phù hợp."

    except Exception as e:
        return f"❌ Lỗi khi gợi ý khóa học: {e}"


# ==========================
# TOOL 4: Điều kiện đầu vào
# ==========================

def check_prerequisite(course_name: str) -> str:
    """
    Kiểm tra điều kiện đầu vào của khóa học.
    """
    try:
        if not course_name:
            return "❌ Lỗi: Chưa nhập tên khóa học."

        course_name = course_name.lower()

        if "machine" in course_name:
            return "Yêu cầu: Hoàn thành Python Cơ bản và AI Cơ bản."

        if "ai" in course_name:
            return "Yêu cầu: Biết lập trình Python cơ bản."

        return "Khóa học này không yêu cầu điều kiện đầu vào."

    except Exception as e:
        return f"❌ Lỗi khi kiểm tra điều kiện: {e}"


# ==========================
# TOOL 5: Đăng ký khóa học
# ==========================

def register_course(student: str, course: str) -> str:
    """
    Đăng ký khóa học.
    """
    try:
        if not student:
            return "❌ Lỗi: Chưa nhập tên sinh viên."

        if not course:
            return "❌ Lỗi: Chưa nhập tên khóa học."

        return (
            "✅ Đăng ký thành công!\n"
            f"Sinh viên: {student}\n"
            f"Khóa học: {course}"
        )

    except Exception as e:
        return f"❌ Lỗi khi đăng ký khóa học: {e}"


# ==========================
# Tool Registry
# ==========================

AVAILABLE_TOOLS = {
    "search_courses": search_courses,
    "get_course_detail": get_course_detail,
    "recommend_course": recommend_course,
    "check_prerequisite": check_prerequisite,
    "register_course": register_course,
}