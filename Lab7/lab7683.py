def run_code(code):
    # Виконання рядка з кодом та обробка можливої помилки
    try:
        exec(code)
    except Exception:
        print("Not fulfilled")
    else:
        print("Successfully")
    finally:
        print("Done")


for _ in range(3):
    run_code(input())