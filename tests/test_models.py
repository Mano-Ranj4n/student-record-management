from models import Student


def make_student():
    return Student("S101", "Asha", "BCA", 1, 85.5)


def test_to_dict_returns_expected_fields():
    s = make_student()
    assert s.to_dict() == {
        "student_id": "S101",
        "name": "Asha",
        "course": "BCA",
        "semester": 1,
        "marks": 85.5,
    }


def test_round_trip_preserves_all_fields():
    data = make_student().to_dict()
    assert Student.from_dict(data).to_dict() == data


def test_from_dict_converts_strings_to_numbers():
    s = Student.from_dict({
        "student_id": "S102",
        "name": "Ravi",
        "course": "BCA",
        "semester": "2",
        "marks": "72.5",
    })
    assert isinstance(s.semester, int)
    assert s.semester == 2
    assert isinstance(s.marks, float)
    assert s.marks == 72.5


def test_same_id_students_are_equal():
    a = Student("S101", "Asha", "BCA", 1, 85.5)
    b = Student("S101", "Other", "MCA", 3, 10.0)
    assert a == b


def test_different_id_students_are_not_equal():
    a = Student("S101", "Asha", "BCA", 1, 85.5)
    b = Student("S102", "Asha", "BCA", 1, 85.5)
    assert a != b


def test_student_is_not_equal_to_non_student():
    assert make_student() != "S101"


def test_equal_students_have_equal_hashes():
    a = Student("S101", "Asha", "BCA", 1, 85.5)
    b = Student("S101", "Other", "MCA", 3, 10.0)
    assert hash(a) == hash(b)


def test_equal_students_collapse_in_a_set():
    a = Student("S101", "Asha", "BCA", 1, 85.5)
    b = Student("S101", "Other", "MCA", 3, 10.0)
    assert len({a, b}) == 1
