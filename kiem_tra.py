"""Tự kiểm tra: python kiem_tra.py (4 mục). Test do mình tự viết vì đề không kèm bản gốc."""
import ast, inspect, random, subprocess, sys, time
import chuyen_theo_gio as m
from chuyen_theo_gio import (make_trips, check_window, window_sums, busiest, quietest,
                             moving_average, format_window)

ok_all = True
def check(name, cond):
    global ok_all
    print(("  OK  " if cond else "  LỖI ") + name)
    ok_all &= bool(cond)

print("Mục 1: cửa sổ trượt")
t = make_trips()
check("24 giờ", len(t) == 24)
check("k=3: 5 khung đầu 80, 50, 45, 90, 260", window_sums(t, 3)[:5] == [80, 50, 45, 90, 260])
check("số khung n-k+1", all(len(window_sums(t, k)) == 24 - k + 1 for k in range(1, 25)))
random.seed(8)
good = True
for _ in range(300):
    arr = [random.randint(0, 100) for _ in range(random.randint(0, 20))]
    for k in range(1, 24):
        exp = [sum(arr[i:i + k]) for i in range(len(arr) - k + 1)]
        good &= window_sums(arr, k) == exp
check("khớp cách cộng lại từ đầu trên 300 dãy ngẫu nhiên", good)
check("check_window", check_window("1", 24) and check_window("24", 24) and not check_window("0", 24) and not check_window("25", 24) and not check_window("abc", 24) and not check_window("", 24) and not check_window("2.5", 24))

print("Mục 2: đông nhất / vắng nhất và các bẫy 1-4")
check("k=3 đông nhất 17h-19h, 1410", busiest(t, 3) == (17, 1410) and format_window(17, 3) == "17h-19h")
check("bẫy 1: k=1 giờ 8 và 18 cùng 510 lấy 8h-8h", busiest(t, 1) == (8, 510) and t[8] == t[18] == 510)
check("bẫy 2: k=1 có 24 khung, k=24 đúng một khung 0h-23h", len(window_sums(t, 1)) == 24 and window_sums(t, 24) == [sum(t)] and format_window(0, 24) == "0h-23h")
check("vắng nhất k=1: 3h-3h, 10 chuyến", quietest(t, 1) == (3, 10))
print("      (vắng nhất k=6:", quietest(t, 6), ")")
check("vắng nhất lấy khung sớm khi bằng nhau", quietest([5, 1, 1, 5, 1, 1], 2) == (1, 2))
check("bẫy 3: k sai trả [] hoặc None", all(window_sums(t, k) == [] and busiest(t, k) is None and quietest(t, k) is None and moving_average(t, k) == [] for k in (0, -1, 25, 100, "3", 2.5, True, None)))
check("dãy rỗng", window_sums([], 1) == [] and busiest([], 1) is None)
before = list(t); busiest(t, 5); quietest(t, 5); moving_average(t, 5); window_sums(t, 5)
check("bẫy 4: dữ liệu gốc không đổi", t == before == make_trips())
check("trung bình trượt k=3, 22 khung", len(moving_average(t, 3)) == 22 and f"{moving_average(t, 3)[0]:.1f}" == "26.7")

print("Mục 3: bẫy 5, 300.000 giờ, khung 100.000")
big = [random.randint(0, 1000) for _ in range(300000)]
t0 = time.perf_counter(); sums = window_sums(big, 100000); best = busiest(big, 100000); dt = time.perf_counter() - t0
check(f"300.000 giờ, k = 100.000 trong {dt:.2f}s (< 2s), có {len(sums)} khung", dt < 2 and len(sums) == 200001)
check("kết quả khớp tổng trực tiếp ở vài khung", all(sums[i] == sum(big[i:i + 100000]) for i in (0, 1, 777, 200000)))
tree = ast.parse(inspect.getsource(m.window_sums))
check("không gọi sum() trong vòng lặp", not [c for loop in ast.walk(tree) if isinstance(loop, (ast.For, ast.While))
                                              for c in ast.walk(loop) if isinstance(c, ast.Call) and getattr(c.func, "id", "") == "sum"])

print("Mục 4: chạy main.py với dữ liệu sai")
inp = "\n".join(["1","2","3","2","1","3","6","4","3","2","0","2","25","2","abc","3","","9","5"]) + "\n"
out = subprocess.run([sys.executable, "main.py"], input=inp, capture_output=True, text=True, timeout=10).stdout
first = moving_average(t, 3)
for line in ["0h: 40 chuyến", "23h: 70 chuyến", "Có 24 giờ", "Đông nhất: 17h-19h, 1410 chuyến", "Đông nhất: 8h-8h, 510 chuyến",
             "Vắng nhất: 0h-5h, 170 chuyến", "Trung bình trượt 3 giờ (22 khung): 26.7 16.7 15.0 30.0 86.7",
             "Lỗi: Số giờ phải là số nguyên từ 1 đến 24", "Lỗi: Chức năng phải từ 1 đến 5"]:
    check(line, line in out)
check("thoát in Tạm biệt!", out.rstrip().endswith("Tạm biệt!"))
print("\nĐẠT CẢ 4 MỤC" if ok_all else "\nCÒN LỖI")
sys.exit(0 if ok_all else 1)
