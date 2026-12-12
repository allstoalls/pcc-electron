from pcc_electron import clipboardMethodName
def main():
    from pcc_electron._support import _Cell as LocalCell
    from pcc_js._support import _Cell as SharedCell
    assert LocalCell is SharedCell
    assert clipboardMethodName(3)=="writeText"
    print("PCC_STANDARD_WHEEL_OK")
main()
