from stock import process_stock

m1 = [
    ("p101", 100.00, 2),
    ("p102", 250.00, 0),
    ("p103", 75.50, 5),
    ("p104", 40.00, -2),
    ("p105", 300.00, 1),
]
m2 = [
    ("e101", 999.99, 3),
    ("e102", 10.00, 500),
    ("e103", 250.00, 0),
    ("e104", 5.50, 120),
    ("e105", 1200.00, 2),
]
m3 = [
    ("c201", 20.00, 10),
    ("c202", 30.00, 15),
    ("c203", 15.00, 0),
    ("c204", 45.50, 5),
    ("c205", 12.99, 40),
]
m4 = [
    ("b301", 5.00, 100),
    ("b302", 7.50, 200),
    ("b303", 3.25, 300),
    ("b304", 12.00, 0),
    ("b305", 6.75, 50),
]
m5 = [
    ("g401", 50.00, 20),
    ("g402", 75.00, 10),
    ("g403", 120.00, 0),
    ("g404", 15.00, 25),
    ("g405", 10.00, 100),
]
m6 = [
    ("h501", 99.99, 5),
    ("h502", 12.50, 80),
    ("h503", 45.00, 15),
    ("h504", 75.75, 0),
    ("h505", 30.00, 12),
]

cases = 0
try:
    # m1 -> include only non-zero qty
    assert process_stock(m1) == (951.0, ['p101', 'p103', 'p104', 'p105'])
    cases += 1
    # m2 -> skip qty=0
    assert process_stock(m2) == (11949.99, ['e101', 'e102', 'e104', 'e105'])
    cases += 1
    # m3 -> skip qty=0
    assert process_stock(m3) == (1039.6, ['c201', 'c202', 'c204', 'c205'])
    cases += 1
    # m4 -> big stock numbers
    assert process_stock(m4) == (2125.0, ['b301', 'b302', 'b303', 'b305'])
    cases += 1
    # m5 -> medium stock
    assert process_stock(m5) == (2850.0, ['g401', 'g402', 'g404', 'g405'])
    cases += 1
    # m6 -> small + skip zero
    assert process_stock(m6) == (2114.9, ['h501', 'h502', 'h503', 'h505'])
    cases += 1
except:
    print(f"failed on test case - {cases}")
finally:
    print(f"finished test case - {cases}/6")
