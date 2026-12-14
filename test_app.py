import app


def test_gui_xe():
    app.bai_xe.clear()
    assert app.gui_xe("75A-11111", "xe_may", 8) is True
    assert app.gui_xe("75A-11111", "xe_may", 9) is False  # trung bien so
    assert app.gui_xe("75B-22222", "xe_dap", 9) is False  # loai xe khong hop le
    assert app.gui_xe("75B-22222", "o_to", 9) is True
    assert app.gui_xe("75C-33333", "xe_may", 10) is True
    assert app.gui_xe("75D-44444", "xe_may", 11) is False  # bai da day 3 xe
    assert len(app.bai_xe) == 3
    print("PASS test_gui_xe")


if __name__ == "__main__":
    test_gui_xe()