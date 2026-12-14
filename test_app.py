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
    assert app.xem_bai_xe() == 3
    app.gui_xe("75A-11111", "xe_may", 8)
    app.gui_xe("75B-22222", "o_to", 9)
    assert app.xem_bai_xe() == 1
    app.gui_xe("75C-33333", "xe_may", 10)
    assert app.xem_bai_xe() == 0
    print("PASS test_xem_bai_xe")


def test_lay_xe():
    app.bai_xe.clear()
    app.gui_xe("75A-11111", "xe_may", 8)
    app.gui_xe("75B-22222", "o_to", 9)

    # Truong hop bien: bien so khong ton tai hoac gio_ra < gio_vao
    assert app.lay_xe("75Z-99999", 10) == -1
    assert app.lay_xe("75A-11111", 7) == -1
    assert len(app.bai_xe) == 2  # giu nguyen bai xe

    # Xe may gui dung 2 gio dau (8h -> 10h): chi tinh gia co ban 3000
    assert app.lay_xe("75A-11111", 10) == 3000
    assert len(app.bai_xe) == 1

    # O to gui 5 gio (9h -> 14h): gia co ban 20000 + 3 gio vuot * PHI_MOI_GIO
    expected_oto = 20000 + 3 * app.PHI_MOI_GIO
    assert app.lay_xe("75B-22222", 14) == expected_oto
    assert len(app.bai_xe) == 0
    print("PASS test_lay_xe")


if __name__ == "__main__":
    test_gui_xe()
    test_xem_bai_xe()
    test_lay_xe()