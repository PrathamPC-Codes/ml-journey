from crcl import crcl
if crcl(60, 72, 1.0, "M") == 80.0:
    print("Male test PASS")
else:
    print("Male test FAIL")
if crcl(60, 72, 1.0, "F") == 68.0:
    print("Female test PASS")
else:
    print("Female test FAIL")
    