import unittest
from netbox_transform import transform

class InventoryTests(unittest.TestCase):
    def row(self, vid=10, name="USERS", site="lab"):
        return {"vid": vid, "name": name, "site": {"slug": site}}
    def test_sort_filter(self):
        self.assertEqual(transform([self.row(20), self.row(), self.row(site="remote")], "lab"),
                         {"vlans": [{"id": 10, "name": "USERS"}, {"id": 20, "name": "USERS"}]})
    def test_reject(self):
        for rows in ([self.row(4095)], [self.row(True)], [self.row(name="x\nshutdown")],
                     [self.row(), self.row()], [self.row(site="remote")]):
            with self.subTest(rows=rows), self.assertRaises(ValueError):
                transform(rows, "lab")

if __name__ == "__main__":
    unittest.main()
