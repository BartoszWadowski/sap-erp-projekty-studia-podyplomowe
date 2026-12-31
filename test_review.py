import unittest
from review import read, review, INPUT, HISTORY, OUTPUT


class ReviewTests(unittest.TestCase):
    def setUp(self):
        self.rows = read(INPUT)
        self.history = read(HISTORY)

    def test_scenario(self):
        result = list(review(self.rows, self.history))
        self.assertEqual([x[3] for x in result], ['', 'GR', 'PRICE', 'DUP', 'SOD1', 'SOD2', 'PO|GR', ''])
        self.assertEqual(sum(int(x[4].replace('.', '')) for x in result if x[2] == 'REVIEW'), 560000)

    def test_saved_report(self):
        self.assertEqual([list(r.values()) for r in read(OUTPUT)], list(review(self.rows, self.history)))

    def test_partial_delivery_resolved(self):
        self.rows[1]['received'] = '90'
        self.assertEqual(list(review(self.rows, self.history))[1][2], 'CLEAR')

    def test_duplicate_in_batch(self):
        a = self.rows[0]
        b = dict(a, po_line='second', invoice=' a01 ')
        self.assertEqual([r[3] for r in review([a, b], [])], ['DUP', 'DUP'])

    def test_missing_owner(self):
        with self.assertRaises(ValueError):
            list(review([dict(self.rows[0], receiver='')], []))

    def test_multiple_proposals_same_line(self):
        with self.assertRaises(ValueError):
            list(review(self.rows * 2, []))

    def test_negative_quantity(self):
        with self.assertRaises(ValueError):
            list(review([dict(self.rows[0], qty='-1')], []))

    def test_order_limit_only(self):
        self.assertEqual(next(review([dict(self.rows[0], ordered='99')], []))[3], 'PO')
