import unittest

from zpl import Label


class StoredFormatTest(unittest.TestCase):
    def test_recall_saved_format_with_variable_data(self):
        filename = "E:BIN.ZPL"
        template = Label(25)
        template.saveFormat(filename)
        template.origin(2, 2)
        template.write_field_number(1)
        template.endorigin()
        self.assertIn("^DFE:BIN.ZPL^FS", template.dumpZPL())

        label = Label(25)
        label.run_script(filename)
        label.write_field_number(1)
        label.write_text("A-17")
        label.endorigin()
        self.assertIn("^XFE:BIN.ZPL^FS^FN1^FDA-17^FS", label.dumpZPL())

    def test_recall_multiple_formats_in_order(self):
        label = Label(25)
        label.run_script("R:HEADER.ZPL")
        label.run_script("E:ITEM.ZPL")
        self.assertIn("^XFR:HEADER.ZPL^FS^XFE:ITEM.ZPL^FS", label.dumpZPL())
