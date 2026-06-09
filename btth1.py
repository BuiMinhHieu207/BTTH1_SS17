raw_logs = []
processed_logs = []

def menu():
    print("============= SECURITY LOG ANALYZER =============")
    print("1. Nhập và làm sạch dữ liệu Log thô")
    print("2. Lọc các Log cảnh báo mức độ cao (ERROR/CRITICAL)")
    print("3. Mã hóa địa chỉ IP (Masking)")
    print("4. Đóng hệ thống")
    print("=================================================")

def input_clean_value ():
    global raw_logs 
    input_value = input("Nhập vào một đoạn log thô (có thể chứa ký tự rác như !, @, #, $): ")

    table = str.maketrans("","","!@#$")
    clean_value = input_value.translate(table)

    raw_logs = clean_value.split(";")
    print(f"Đã làm sạch và lưu {len(raw_logs)} dòng log vào hệ thống")

def list_comprehension ():
    global processed_logs
    processed_logs = [
        log for log in raw_logs
        if "error" in log.lower() or "critical" in log.lower()
    ]

    print(f"tìm thấy {len(processed_logs)} cảnh báo nguy hiểm:")
    for log in processed_logs:
        print(f"- {log}")

def encryption_ip ():
    i = 0
    masked_logs = []

    for log in processed_logs:
        words = log.split()
        for i in range(len(words)):
            ip = words[i].split(".")
            if((len(ip) == 4) and (all(part.isdigit() for part in ip))):
                words[i] = ".".join(ip[:2]+["*","*"])

        masked_logs.append(" ".join(words))
    print("Báo cáo log an toàn: ")
    for i, log in enumerate(masked_logs, start=1):
        print(f"{i}. {log}")
    return masked_logs

def main ():
    while True:
        menu()
        choice = input("Chọn chức năng (1-4): ")
        match(choice):
            case "1":
                input_clean_value ()
            case "2":
                if(not raw_logs):
                    print("Chưa có dữ liệu log, vui lòng thực hiện chức năng 1")
                else:
                    list_comprehension ()
            case "3":
                if(not raw_logs):
                    print("Chưa có dữ liệu log, vui lòng thực hiện chức năng 1")
                else:
                    encryption_ip ()
            case "4":
                print("Kết thúc chương trình")
                break
            case _:
                print("Lựa chọn không hợp lệ!")

main()
