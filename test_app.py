import app


def test_gui_xe():
    app.bai_xe.clear()
    assert app.gui_xe("75A-11111", "xe_may", 8) is True
    assert app.gui_xe("75A-11111", "xe_may", 9) is False
    assert app.gui_xe("75B-22222", "xe_dap", 9) is False
    assert app.gui_xe("75B-22222", "o_to", 9) is True
    assert app.gui_xe("75C-33333", "xe_may", 10) is True
    assert app.gui_xe("75D-44444", "xe_may", 11) is False
    assert len(app.bai_xe) == 3
    print("PASS test_gui_xe")


def test_xem_bai_xe():
    app.bai_xe.clear()
    assert app.xem_bai_xe() == 3  # bai trong con 3 cho
    app.gui_xe("75A-11111", "xe_may", 8)
    app.gui_xe("75B-22222", "o_to", 9)
    assert app.xem_bai_xe() == 1  # da gui 2 xe con 1 cho
    app.gui_xe("75C-33333", "xe_may", 10)
    assert app.xem_bai_xe() == 0  # day bai con 0 cho
    print("PASS test_xem_bai_xe")


if __name__ == "__main__":
    test_gui_xe()
    test_xem_bai_xe()